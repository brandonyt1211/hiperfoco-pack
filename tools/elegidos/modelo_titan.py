"""Heraldo Despierto (fase 2): titán glitch para Entity Model Features (giant.jem + textura).

Misma silueta de titán (piernas gruesas, hombreras, brazos largos con puños de cubo error, núcleo que late,
corona y anillo de cubos), ahora pintado como en el tráiler: vacío negro, damero de textura faltante e
interferencias cian y magenta. Movimientos de glitch: tiembla a saltos, la cabeza y los brazos se tuercen
un instante y aparecen copias corridas (rebanadas) de la cabeza, el torso y un brazo.
Pose de derrota: la copia con vida máxima 7 queda arrodillada.
Unidades: píxeles del modelo (el gigante se dibuja 6 veces más grande).
Uso: python modelo_titan.py <carpeta del paquete>
"""
import os, sys
from glitch import Modelo, guardar, vista, pintor_glitch, GLITCH, con_ataques

R = sys.argv[1]
m = Modelo(128, semilla=7)
c, parte, sub = m.caja, Modelo.parte, Modelo.sub

pierna = lambda sx: [c(sx * 4 - 3, 0, -3, 6, 10, 6, 'cuerpo'),
                     c(sx * 4 - 3.5, 4, -3.6, 7, 3, 7, 'error'),
                     c(sx * 4 - 3.5, 0, -3.5, 7, 1.5, 7, 'error')]          # pies que se deshacen
cuerpo = [
    c(-7, 10, -4, 14, 12, 8, 'cuerpo'),
    c(-5, 8, -3, 10, 3, 6, 'cuerpo'),
    c(-9.5, 19, -4.5, 5, 4, 9, 'cuerpo'),
    c(4.5, 19, -4.5, 5, 4, 9, 'cuerpo'),
    c(-1, 13, 4, 2, 8, 3, 'error'),
    c(-4, 18, 4, 2, 3, 4, 'error'),
    c(2, 18, 4, 2, 3, 4, 'error'),
    c(-1, 21, 4, 2, 4, 4, 'error'),
]
nucleo = sub("nucleo", [0, -6, -4.5], [c(-2, -2, -2, 4, 4, 4, 'nucleo')])
orbita = sub("orbita", [0, -6, 0], [c(10, 0, -1, 2, 2, 2, 'nucleo'), c(-12, 2, -1, 2, 2, 2, 'nucleo'),
                                    c(-1, -2, 10, 2, 2, 2, 'nucleo'), c(-1, 3, -12, 2, 2, 2, 'nucleo'),
                                    c(8, 5, 7, 1.5, 1.5, 1.5, 'eco'), c(-9, -3, -8, 1.5, 1.5, 1.5, 'eco')])
reb_torso = sub("reb_torso", [0, -6, 0], [c(-10, -1, -4.2, 14, 3, 8.4, 'eco')])        # rebanada corrida del torso
cabeza = [c(-4, 22, -4.5, 8, 8, 8, 'ojos'), c(-4.5, 22, -5, 9, 2, 1, 'error')]
corona = sub("corona", [0, 10, 0], [c(-5.5, 0, -0.75, 1.5, 1.5, 1.5, 'nucleo'), c(4, 0.5, -0.75, 1.5, 1.5, 1.5, 'nucleo'),
                                    c(-0.75, 1, -5.5, 1.5, 1.5, 1.5, 'nucleo'), c(-0.75, -0.5, 4, 1.5, 1.5, 1.5, 'nucleo'),
                                    c(-1, 2.5, -1, 2, 2, 2, 'nucleo')])
reb_cabeza = sub("reb_cabeza", [0, 0, 0], [c(-1.5, 3, -4.7, 8, 2.5, 8.4, 'eco')])      # rebanada corrida de la cara
fantasma = sub("fantasma", [0, 0, 0], [c(-6.5, 0.5, -4.2, 8, 8, 8, 'eco')])            # cabeza fantasma desplazada
brazo = lambda sx: [c(sx * 10.5 - 2.5, 5, -2.5, 5, 16, 5, 'cuerpo'),
                    c(sx * 10.5 - 3.5, 12, -3, 7, 2, 6, 'error'),
                    c(sx * 10.5 - 3.5, -1, -3.5, 7, 6, 7, 'error')]
reb_brazo = sub("reb_brazo", [0, 0, 0], [c(-3.5, -9, -2.7, 5, 6, 5.4, 'eco')])

modelos = [
    parte("head", (0, 22, 0), cabeza, [corona, reb_cabeza, fantasma]),
    parte("headwear", (0, 22, 0), []),
    parte("body", (0, 22, 0), cuerpo, [nucleo, orbita, reb_torso]),
    parte("right_arm", (10.5, 20.5, 0), brazo(1), [reb_brazo]),
    parte("left_arm", (-10.5, 20.5, 0), brazo(-1)),
    parte("right_leg", (4, 10, 0), pierna(1)),
    parte("left_leg", (-4, 10, 0), pierna(-1)),
]

def vis(cond):
    return {k: f"if({cond}, 1, 0)" for k in ('sx', 'sy', 'sz')}

anim = dict(GLITCH)
anim.update({
    # Pose de derrota: la copia del Heraldo vencido tiene vida máxima 7.
    "varb.rendido": "max_health > 6.5 && max_health < 7.5",
    "corona.ry": "age * 0.08 + if(varb.g1, 1.2, 0)",
    "corona.rx": "sin(age * 0.05) * 0.15",
    "nucleo.ry": "age * 0.05",
    "nucleo.sx": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(varb.dolor, 0.35, 0))",
    "nucleo.sy": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(varb.dolor, 0.35, 0))",
    "nucleo.sz": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(varb.dolor, 0.35, 0))",
    "orbita.ry": "-age * 0.045 + if(varb.g2, 0.9, 0)",
    "orbita.rx": "sin(age * 0.03) * 0.25",
    # Movimientos de glitch: tirones bruscos de cabeza, torso y brazos.
    "head.rx": "if(varb.rendido, 0.6, torad(head_pitch)) + if(varb.g1, 0.35 * sin(age * 41), 0)",
    "head.ry": "torad(head_yaw) + if(varb.g1, 0.5 * sin(age * 37), 0)",
    "head.rz": "if(varb.g2, 0.3 * sin(age * 29), 0)",
    "body.rx": "if(varb.rendido, 0.28 + sin(age * 0.2) * 0.015, sin(age * 0.06) * 0.02)",
    "body.rz": "if(varb.g2, 0.1 * sin(age * 47), 0)",
    "right_arm.rx": "if(varb.rendido, -0.55 + sin(age * 0.2) * 0.03, -0.15 + sin(age * 0.06) * 0.06 + sin(limb_swing * 0.6662) * 0.5 * limb_speed) + if(varb.g1, 0.5 * sin(age * 33), 0)",
    "left_arm.rx": "if(varb.rendido, -0.35 - sin(age * 0.2) * 0.03, -0.15 - sin(age * 0.06) * 0.06 - sin(limb_swing * 0.6662) * 0.5 * limb_speed) + if(varb.g2, 0.45 * sin(age * 39), 0)",
    "right_arm.rz": "if(varb.rendido, 0.18, 0.08) + if(varb.g2, 0.25 * sin(age * 43), 0)",
    "left_arm.rz": "if(varb.rendido, -0.18, -0.08) - if(varb.g1, 0.25 * sin(age * 31), 0)",
    # Arrodillado: las piernas se acortan desde la cadera (rodillas en el suelo) en vez de girarlas,
    # que de lado parecía sentado. La copia vencida se invoca 2 bloques más abajo para apoyar las rodillas.
    "right_leg.rx": "if(varb.rendido, -0.15, cos(limb_swing * 0.6662) * 1.4 * limb_speed)",
    "right_leg.sy": "if(varb.rendido, 0.45, 1)",
    "left_leg.sy": "if(varb.rendido, 0.45, 1)",
    "left_leg.rx": "if(varb.rendido, 0.1, cos(limb_swing * 0.6662 + 3.1416) * 1.4 * limb_speed)",
})
for k, v in vis("varb.g1 || varb.dolor").items(): anim["reb_cabeza." + k] = v
for k, v in vis("varb.g2").items(): anim["fantasma." + k] = v
for k, v in vis("varb.g2 || varb.dolor").items(): anim["reb_torso." + k] = v
for k, v in vis("varb.g1").items(): anim["reb_brazo." + k] = v

anim = con_ataques(anim)
base = guardar(m, 'giant', 'heraldo_despierto', modelos, anim, R)
vista(base, [x for x in modelos], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview_titan.png'))
print('titán listo')
