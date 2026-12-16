package hiperfoco.elegidos;

import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.sound.SoundInstance;
import net.minecraft.client.sound.SoundManager;
import net.minecraft.sound.SoundCategory;

import java.util.ArrayList;
import java.util.List;

/**
 * Mientras suena una voz de la historia (elegidos:voz.*), baja poco a poco el resto de sonidos del juego
 * (música, ambiente, mobs, bloques...) y los devuelve a su volumen al terminar. La categoría «Voz» y el
 * volumen general no se tocan. El factor lo aplica SonidoMixin al volumen de cada categoría.
 */
public final class Atenuador {
    /** Cuánto suenan las demás categorías mientras habla alguien (0,28 = un 72 % más bajo). */
    private static final float BAJO = 0.28f;
    public static volatile float factor = 1.0f;

    private static final List<SoundInstance> voces = new ArrayList<>();
    private static final List<Integer> desde = new ArrayList<>();
    private static boolean registrado = false;
    private static int tick = 0;

    private Atenuador() {}

    public static void iniciar() {
        ClientTickEvents.END_CLIENT_TICK.register(Atenuador::alTick);
    }

    private static void alTick(MinecraftClient mc) {
        SoundManager sm = mc.getSoundManager();
        if (sm == null) return;
        tick++;
        if (!registrado) {
            sm.registerListener((sonido, conjunto) -> {
                if (sonido != null && sonido.getId() != null && "elegidos".equals(sonido.getId().getNamespace())
                        && sonido.getId().getPath().startsWith("voz.")) {
                    synchronized (voces) { voces.add(sonido); desde.add(tick); }
                }
            });
            registrado = true;
        }
        boolean hablando;
        synchronized (voces) {
            for (int i = voces.size() - 1; i >= 0; i--) {
                // margen de 10 ticks: una voz en streaming tarda un instante en empezar
                if (tick - desde.get(i) > 10 && !sm.isPlaying(voces.get(i))) { voces.remove(i); desde.remove(i); }
            }
            hablando = !voces.isEmpty();
        }
        float objetivo = hablando ? BAJO : 1.0f;
        float antes = factor;
        // baja rápido (~0,4 s) y vuelve más lento (~1 s) para que no se note el salto
        float paso = hablando ? 0.09f : 0.04f;
        if (Math.abs(objetivo - factor) <= paso) factor = objetivo;
        else factor += objetivo > factor ? paso : -paso;
        if (factor != antes) {
            for (SoundCategory c : SoundCategory.values()) {
                if (c != SoundCategory.MASTER && c != SoundCategory.VOICE) {
                    sm.updateSoundVolume(c, mc.options.getSoundVolume(c));
                }
            }
        }
    }
}
