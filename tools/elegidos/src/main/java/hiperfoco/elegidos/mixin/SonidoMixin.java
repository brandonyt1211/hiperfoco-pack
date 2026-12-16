package hiperfoco.elegidos.mixin;

import hiperfoco.elegidos.Atenuador;
import net.minecraft.client.sound.SoundSystem;
import net.minecraft.sound.SoundCategory;
import org.jetbrains.annotations.Nullable;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Aplica el factor del Atenuador al volumen de cada categoría, salvo «Voz» y el volumen general. */
@Mixin(SoundSystem.class)
public abstract class SonidoMixin {
    @Inject(method = "getSoundVolume", at = @At("RETURN"), cancellable = true)
    private void elegidos$atenuar(@Nullable SoundCategory categoria, CallbackInfoReturnable<Float> cir) {
        float f = Atenuador.factor;
        if (f < 1.0f && categoria != null && categoria != SoundCategory.MASTER && categoria != SoundCategory.VOICE) {
            cir.setReturnValue(cir.getReturnValue() * f);
        }
    }
}
