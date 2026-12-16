package hiperfoco.elegidos;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.resource.ResourceManagerHelper;
import net.fabricmc.fabric.api.resource.ResourcePackActivationType;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

/**
 * Registra el paquete de recursos «Los Elegidos del Caos» siempre activo. Fabric lo pone arriba de la
 * lista, así sus modelos y texturas (jefe, Espejos, cubo error) ganan a Fresh Animations.
 */
public class Cliente implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        FabricLoader.getInstance().getModContainer("elegidos_del_caos").ifPresent(mod ->
                ResourceManagerHelper.registerBuiltinResourcePack(new Identifier("elegidos", "prioridad"), mod,
                        Text.literal("Los Elegidos del Caos"), ResourcePackActivationType.ALWAYS_ENABLED));
        Atenuador.iniciar();
    }
}
