package hiperfoco.elegidos;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.loader.api.FabricLoader;

import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;

/**
 * Copia las cinemáticas de «Los Elegidos del Caos» a immersive_cinematics/scripts/elegidos/
 * cada vez que arranca el juego o el servidor, para que /icinematics play las encuentre.
 */
public class Instalador implements ModInitializer {
    private static final String[] GUIONES = {"aviso", "despertar", "jefe_aparicion", "jefe_fase2", "jefe_fase3", "jefe_retirada", "jefe_victoria", "prueba_jefe", "prueba_victoria"};

    @Override
    public void onInitialize() {
        try {
            Path destino = FabricLoader.getInstance().getGameDir()
                    .resolve("immersive_cinematics").resolve("scripts").resolve("elegidos");
            Files.createDirectories(destino);
            // borra las cinemáticas antiguas (pruebas y versiones que ya no se usan)
            java.util.Set<String> validos = new java.util.HashSet<>(java.util.Arrays.asList(GUIONES));
            try (java.util.stream.Stream<Path> viejos = Files.list(destino)) {
                for (Path p : (Iterable<Path>) viejos::iterator) {
                    String n = p.getFileName().toString();
                    if (n.endsWith(".json") && !validos.contains(n.substring(0, n.length() - 5))) Files.deleteIfExists(p);
                }
            }
            int copiados = 0;
            for (String g : GUIONES) {
                try (InputStream in = Instalador.class.getResourceAsStream("/elegidos_cinematicas/" + g + ".json")) {
                    if (in == null) continue;
                    Files.copy(in, destino.resolve(g + ".json"), StandardCopyOption.REPLACE_EXISTING);
                    copiados++;
                }
            }
            System.out.println("[Elegidos del Caos] " + copiados + " cinemáticas listas en " + destino);
        } catch (Exception e) {
            System.out.println("[Elegidos del Caos] No se pudieron copiar las cinemáticas: " + e);
        }
    }
}
