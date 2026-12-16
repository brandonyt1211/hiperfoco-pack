package hiperfoco.sugerencias;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.mojang.brigadier.arguments.StringArgumentType;
import net.fabricmc.api.DedicatedServerModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.server.command.CommandManager;
import net.minecraft.server.command.ServerCommandSource;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.Duration;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/** /sugerencia <texto>: guarda la idea en sugerencias/sugerencias.jsonl y la envía a la web y a Discord. */
public class Sugerencias implements DedicatedServerModInitializer {
    static class Config {
        String url_web = "";
        String clave = "";
        String discord_webhook = "";
        int espera_segundos = 60;
        int largo_maximo = 300;
    }

    private static final Gson GSON = new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create();
    private static final HttpClient HTTP = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(10)).build();
    private static final Map<UUID, Long> ULTIMA = new ConcurrentHashMap<>();
    private static Config config = new Config();
    private static Path archivo;

    @Override
    public void onInitializeServer() {
        Path cf = FabricLoader.getInstance().getConfigDir().resolve("hiperfoco-sugerencias.json");
        try {
            if (Files.exists(cf)) {
                Config leida = GSON.fromJson(Files.readString(cf, StandardCharsets.UTF_8), Config.class);
                if (leida != null) config = leida;
            }
            Files.writeString(cf, GSON.toJson(config), StandardCharsets.UTF_8);
        } catch (Exception e) {
            System.out.println("[Sugerencias] No se pudo leer la configuración: " + e);
        }
        archivo = FabricLoader.getInstance().getGameDir().resolve("sugerencias").resolve("sugerencias.jsonl");

        CommandRegistrationCallback.EVENT.register((dispatcher, registryAccess, environment) -> {
            dispatcher.register(CommandManager.literal("sugerencia")
                    .executes(ctx -> {
                        ctx.getSource().sendFeedback(() -> Text.literal("Uso: /sugerencia <tu idea para el servidor>").formatted(Formatting.YELLOW), false);
                        return 1;
                    })
                    .then(CommandManager.argument("texto", StringArgumentType.greedyString())
                            .executes(ctx -> enviar(ctx.getSource(), StringArgumentType.getString(ctx, "texto")))));
            dispatcher.register(CommandManager.literal("sugerencias")
                    .requires(s -> s.hasPermissionLevel(2))
                    .executes(ctx -> listar(ctx.getSource())));
        });
    }

    private static int enviar(ServerCommandSource src, String texto) {
        ServerPlayerEntity jugador = src.getPlayer();
        texto = texto.replace('\n', ' ').trim();
        if (texto.length() < 5) {
            src.sendError(Text.literal("Escribe un poco más: la sugerencia es muy corta."));
            return 0;
        }
        if (texto.length() > config.largo_maximo) texto = texto.substring(0, config.largo_maximo);

        String nombre = jugador != null ? jugador.getName().getString() : "Consola";
        if (jugador != null && !src.hasPermissionLevel(2)) {
            long ahora = System.currentTimeMillis();
            Long antes = ULTIMA.get(jugador.getUuid());
            long faltan = antes == null ? 0 : (antes + config.espera_segundos * 1000L - ahora) / 1000L;
            if (faltan > 0) {
                src.sendError(Text.literal("Espera " + faltan + " s antes de enviar otra sugerencia."));
                return 0;
            }
            ULTIMA.put(jugador.getUuid(), ahora);
        }

        JsonObject s = new JsonObject();
        s.addProperty("fecha", OffsetDateTime.now().toString());
        s.addProperty("jugador", nombre);
        s.addProperty("uuid", jugador != null ? jugador.getUuidAsString() : "");
        s.addProperty("texto", texto);
        if (jugador != null) {
            BlockPos p = jugador.getBlockPos();
            s.addProperty("dimension", jugador.getWorld().getRegistryKey().getValue().toString());
            s.addProperty("x", p.getX());
            s.addProperty("y", p.getY());
            s.addProperty("z", p.getZ());
        }

        guardar(s);
        publicar(s);
        src.sendFeedback(() -> Text.literal("¡Gracias, " + nombre + "! Tu sugerencia llegó a los administradores.").formatted(Formatting.GREEN), false);
        return 1;
    }

    private static synchronized void guardar(JsonObject s) {
        try {
            Files.createDirectories(archivo.getParent());
            Files.writeString(archivo, new Gson().toJson(s) + "\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (Exception e) {
            System.out.println("[Sugerencias] No se pudo guardar: " + e);
        }
    }

    private static void publicar(JsonObject s) {
        if (!config.url_web.isBlank()) {
            JsonObject cuerpo = s.deepCopy();
            cuerpo.addProperty("clave", config.clave);
            post(config.url_web, new Gson().toJson(cuerpo));
        }
        if (!config.discord_webhook.isBlank()) {
            JsonObject d = new JsonObject();
            d.addProperty("username", "Sugerencias Hiperfoco");
            d.addProperty("content", "💡 **" + s.get("jugador").getAsString() + "**: " + s.get("texto").getAsString());
            JsonObject menciones = new JsonObject();
            menciones.add("parse", new JsonArray());
            d.add("allowed_mentions", menciones);
            post(config.discord_webhook, new Gson().toJson(d));
        }
    }

    private static void post(String url, String json) {
        try {
            HttpRequest req = HttpRequest.newBuilder(URI.create(url))
                    .timeout(Duration.ofSeconds(15))
                    .header("Content-Type", "application/json; charset=utf-8")
                    .POST(HttpRequest.BodyPublishers.ofString(json, StandardCharsets.UTF_8))
                    .build();
            HTTP.sendAsync(req, HttpResponse.BodyHandlers.discarding())
                    .exceptionally(e -> { System.out.println("[Sugerencias] Envío fallido a " + URI.create(url).getHost() + ": " + e); return null; });
        } catch (Exception e) {
            System.out.println("[Sugerencias] URL inválida en la configuración: " + e);
        }
    }

    private static int listar(ServerCommandSource src) {
        try {
            if (archivo == null || !Files.exists(archivo)) {
                src.sendFeedback(() -> Text.literal("Todavía no hay sugerencias.").formatted(Formatting.GRAY), false);
                return 1;
            }
            List<String> lineas = Files.readAllLines(archivo, StandardCharsets.UTF_8);
            int desde = Math.max(0, lineas.size() - 10);
            src.sendFeedback(() -> Text.literal("=== Últimas sugerencias (" + lineas.size() + " en total) ===").formatted(Formatting.GOLD), false);
            for (String l : lineas.subList(desde, lineas.size())) {
                JsonObject s = GSON.fromJson(l, JsonObject.class);
                String linea = s.get("jugador").getAsString() + ": " + s.get("texto").getAsString();
                src.sendFeedback(() -> Text.literal(linea), false);
            }
        } catch (Exception e) {
            src.sendError(Text.literal("No se pudieron leer las sugerencias: " + e.getMessage()));
        }
        return 1;
    }
}
