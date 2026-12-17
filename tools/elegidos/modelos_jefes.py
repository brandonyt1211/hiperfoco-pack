"""Heraldo del Eco (fase 1) y Espejos del Eco: modelos glitch propios, solo para ellos (por nombre).

- Fase 1 (esqueleto wither llamado «Heraldo del Eco»): figura humana de vacío, no un esqueleto: torso y
  extremidades gruesas, capa rasgada, guanteletes de cubo error, núcleo en el pecho, corona de 3 cubos y
  fragmentos que lo orbitan. Glitch: tirones bruscos y copias corridas de la cabeza y el torso.
- Espejo del Eco (ilusionador): misma piel de vacío con túnica, cara de espejo roto y esquirlas cian.
El resto de esqueletos wither e ilusionadores siguen con su modelo normal (variante 1).
Uso: python modelos_jefes.py <carpeta del paquete>
"""
import os, sys
from glitch import Modelo, guardar, vista, GLITCH, pintor_glitch, CIAN, BLANCO, NEG, MAG, con_ataques

R = sys.argv[1]
AQUI = os.path.dirname(os.path.abspath(__file__))
CEM = os.path.join(R, 'assets/minecraft/optifine/cem')

def vis(cond):
    return {k: f"if({cond}, 1, 0)" for k in ('sx', 'sy', 'sz')}

def propiedades(nombre, patron):
    with open(os.path.join(CEM, nombre + '.properties'), 'w') as f:
        f.write(f"models.1=2\nname.1={patron}\n")

# ================================================= Fase 1: Heraldo del Eco
m = Modelo(128, semilla=21)
c, parte, sub = m.caja, Modelo.parte, Modelo.sub
corona = sub("corona", [0, 11, 0], [c(-4.5, 0, -0.6, 1.2, 1.2, 1.2, 'nucleo'), c(3.3, 0.6, -0.6, 1.2, 1.2, 1.2, 'nucleo'),
                                    c(-0.75, 1.2, -0.75, 1.5, 1.5, 1.5, 'nucleo')])
reb_cabeza = sub("reb_cabeza", [0, 0, 0], [c(-1, 3, -4.3, 8, 2, 8.6, 'eco')])
fantasma = sub("fantasma", [0, 0, 0], [c(-7, 0.5, -3.8, 8, 8, 8, 'eco')])
cuerpo = [c(-4, 12, -2, 8, 12, 4, 'cuerpo'),
          c(-4.5, 22, -2.5, 9, 2, 5, 'error'),                 # cuello de error
          c(-4, 3, 2, 8, 19, 0.5, 'capa')]                     # capa rasgada
nucleo = sub("nucleo", [0, -6, -2.6], [c(-1.5, -1.5, -0.6, 3, 3, 1.2, 'nucleo')])
fragmentos = sub("fragmentos", [0, -6, 0], [c(7, 1, -0.5, 1, 1, 1, 'nucleo'), c(-8, -2, -0.5, 1, 1, 1, 'nucleo'),
                                             c(-0.5, 3, 6.5, 1, 1, 1, 'eco'), c(-0.5, -3, -7.5, 1, 1, 1, 'nucleo')])
reb_torso = sub("reb_torso", [0, -6, 0], [c(-6.5, -1, -2.3, 8, 2.5, 4.6, 'eco')])
brazo = lambda sx: [c(sx * 6 - 2, 12, -2, 4, 12, 4, 'cuerpo'),
                    c(sx * 6 - 2.5, 11, -2.5, 5, 4, 5, 'error'),          # guantelete de cubo error
                    c(sx * 6 - 2.5, 21, -2.5, 5, 2, 5, 'error')]          # hombro
pierna = lambda sx: [c(sx * 2 - 2, 0, -2, 4, 12, 4, 'cuerpo'),
                     c(sx * 2 - 2.3, 0, -2.3, 4.6, 1.5, 4.6, 'error')]
f1 = [
    parte("head", (0, 24, 0), [c(-4, 24, -4, 8, 8, 8, 'ojos')], [corona, reb_cabeza, fantasma]),
    parte("headwear", (0, 24, 0), []),
    parte("body", (0, 24, 0), cuerpo, [nucleo, fragmentos, reb_torso]),
    parte("right_arm", (5, 22, 0), brazo(1)),
    parte("left_arm", (-5, 22, 0), brazo(-1)),
    parte("right_leg", (2, 12, 0), pierna(1)),
    parte("left_leg", (-2, 12, 0), pierna(-1)),
]
a1 = dict(GLITCH)
a1.update({
    "corona.ry": "age * 0.12 + if(varb.g1, 1.4, 0)",
    "fragmentos.ry": "age * 0.07",
    "fragmentos.rx": "sin(age * 0.04) * 0.3",
    "nucleo.sx": "1 + 0.15 * sin(age * 0.35) + if(varb.dolor, 0.4, 0)",
    "nucleo.sy": "1 + 0.15 * sin(age * 0.35) + if(varb.dolor, 0.4, 0)",
    "head.rx": "torad(head_pitch) + if(varb.g1, 0.4 * sin(age * 41), 0)",
    "head.ry": "torad(head_yaw) + if(varb.g1, 0.6 * sin(age * 37), 0)",
    "head.rz": "if(varb.g2, 0.35 * sin(age * 29), 0)",
    "body.rz": "if(varb.g2, 0.12 * sin(age * 47), 0)",
    "right_arm.rz": "0.06 + if(varb.g2, 0.3 * sin(age * 43), 0)",
    "left_arm.rz": "-0.06 - if(varb.g1, 0.3 * sin(age * 31), 0)",
})
for k, v in vis("varb.g1 || varb.dolor").items(): a1["reb_cabeza." + k] = v
for k, v in vis("varb.g2").items(): a1["fantasma." + k] = v
for k, v in vis("varb.g2 || varb.dolor").items(): a1["reb_torso." + k] = v

def pintor_f1(mm, mat, cara, x, y, w, h, bandas):
    if mat == 'capa':           # capa rasgada: huecos irregulares abajo
        if y > h * 0.55 and (x * 7 + y * 3) % 5 == 0: return None, False
        if y > h * 0.75 and (x + y) % 3 != 0: return None, False
    return pintor_glitch(mm, 'cuerpo' if mat == 'capa' else mat, cara, x, y, w, h, bandas)

a1 = con_ataques(a1)
base = guardar(m, 'wither_skeleton2', 'heraldo_eco', f1, a1, R, pintor=pintor_f1)
propiedades('wither_skeleton', 'pattern:Heraldo?del?Eco')
vista(base, f1, os.path.join(AQUI, 'preview_heraldo.png'))

# ================================================= Espejo del Eco (ilusionador)
e = Modelo(128, semilla=33)
c, parte, sub = e.caja, Modelo.parte, Modelo.sub
esquirlas = sub("esquirlas", [0, -6, 0], [c(6.5, 2, -0.5, 0.8, 2, 0.8, 'espejo'), c(-7.5, -1, -0.5, 0.8, 2, 0.8, 'espejo'),
                                           c(-0.4, 4, 6, 0.8, 2, 0.8, 'espejo'), c(-0.4, -3, -7, 0.8, 2, 0.8, 'espejo')])
reb = sub("reb_cabeza", [0, 0, 0], [c(1.5, 4, -4.3, 8, 2, 8.6, 'eco')])
esp = [
    parte("head", (0, 24, 0), [c(-4, 24, -4, 8, 10, 8, 'cara_espejo'), c(-1, 23, -6, 2, 4, 2, 'cuerpo')], [reb]),
    parte("headwear", (0, 24, 0), []),
    parte("nose", (0, 26, 0), []),
    parte("body", (0, 24, 0), [c(-4, 12, -3, 8, 12, 6, 'cuerpo'), c(-4, 4, -3, 8, 20, 6, 'tunica', inflar=0.5)], [esquirlas]),
    parte("arms", (0, 21, -1), [c(4, 15, -3, 4, 8, 4, 'cuerpo'), c(-8, 15, -3, 4, 8, 4, 'cuerpo'),
                                c(-4, 15, -3, 8, 4, 4, 'error')], rotar=[42.97, 0, 0]),
    parte("right_arm", (5, 22, 0), [c(4, 12, -2, 4, 12, 4, 'cuerpo')]),
    parte("left_arm", (-5, 22, 0), [c(-8, 12, -2, 4, 12, 4, 'cuerpo')]),
    parte("right_leg", (2, 12, 0), [c(0, 0, -2, 4, 12, 4, 'cuerpo')]),
    parte("left_leg", (-2, 12, 0), [c(-4, 0, -2, 4, 12, 4, 'cuerpo')]),
]
ae = dict(GLITCH)
ae.update({
    "esquirlas.ry": "age * 0.1",
    "head.ry": "torad(head_yaw) + if(varb.g2, 0.6 * sin(age * 37), 0)",
    "head.rx": "torad(head_pitch) + if(varb.g1, 0.3 * sin(age * 41), 0)",
    "body.rz": "if(varb.g1, 0.1 * sin(age * 47), 0)",
})
for k, v in vis("varb.g1 || varb.g2 || varb.dolor").items(): ae["reb_cabeza." + k] = v

def pintor_espejo(mm, mat, cara, x, y, w, h, bandas):
    if mat == 'espejo':
        return (CIAN if (x + y) % 2 else BLANCO), True
    if mat == 'cara_espejo' and cara == 'frente':
        # cara de espejo roto: grieta cian y dos ojos blancos
        if y in (4, 5) and x in (1, 2, 5, 6): return (BLANCO if y == 4 else CIAN), True
        if x == y - 1 or x == 9 - y: return CIAN, True
        return (20, 24, 34, 255), False
    if mat == 'tunica':
        if (x + y * 2) % 11 == 0: return MAG, True
        if y in bandas and mm.rnd.random() < 0.4: return bandas[y], True
        v = mm.rnd.randint(10, 22); return (v, v + 2, v + 12, 255), False
    return pintor_glitch(mm, 'cuerpo' if mat == 'cara_espejo' else mat, cara, x, y, w, h, bandas)

base = guardar(e, 'illusioner2', 'espejo_eco', esp, ae, R, pintor=pintor_espejo)
propiedades('illusioner', 'pattern:Espejo?del?Eco*')
vista(base, esp, os.path.join(AQUI, 'preview_espejo.png'))

# ================================================= Fase 2: Heraldo Quebrado (gólem de hierro, ~2.7 bloques)
# Coloso de vacío agrietado: torso ancho y encorvado, brazos larguísimos con puños de cubo error,
# grietas cian que brillan, cabeza hundida con un solo ojo y placas que flotan sobre los hombros.
g = Modelo(128, semilla=57)
c, parte, sub = g.caja, Modelo.parte, Modelo.sub
reb_cab = sub("reb_cabeza", [0, 0, 0], [c(-1.5, 3, -4.3, 8, 2, 8.6, 'eco')])
fant = sub("fantasma", [0, 0, 0], [c(-6, 1, -3.8, 8, 9, 8, 'eco')])
placas = sub("placas", [0, 0, 0], [c(8.5, 4, -2, 3, 1, 4, 'nucleo'), c(-11.5, 5, -2, 3, 1, 4, 'nucleo'),
                                   c(-1, 9, 4, 2, 2, 2, 'nucleo')])
nucleo_g = sub("nucleo", [0, -8, -5.5], [c(-2, -2, -0.6, 4, 4, 1.2, 'nucleo')])
reb_t = sub("reb_torso", [0, -8, 0], [c(-11, -1, -5.2, 18, 3, 10.4, 'eco')])
golem = [
    parte("head", (0, 31, -2), [c(-4, 33, -7.5, 8, 10, 8, 'ojo1'), c(-4.5, 32, -8, 9, 2, 1, 'error')], [reb_cab, fant]),
    parte("body", (0, 31, 0), [c(-9, 19, -6, 18, 12, 11, 'grieta'), c(-4.5, 14, -3, 9, 5, 6, 'cuerpo'),
                               c(-10, 28, -5.5, 6, 4, 10, 'error'), c(4, 28, -5.5, 6, 4, 10, 'error')],
          [placas, nucleo_g, reb_t]),
    parte("right_arm", (0, 31, 0), [c(9, 3.5, -3, 4, 30, 6, 'grieta'), c(8.5, 2, -3.5, 5, 6, 7, 'error')]),
    parte("left_arm", (0, 31, 0), [c(-13, 3.5, -3, 4, 30, 6, 'grieta'), c(-13.5, 2, -3.5, 5, 6, 7, 'error')]),
    parte("right_leg", (4, 13, 0), [c(1.5, 0, -2.5, 6, 16, 5, 'cuerpo'), c(1, 0, -3, 7, 2, 6, 'error')]),
    parte("left_leg", (-5, 13, 0), [c(-7.5, 0, -2.5, 6, 16, 5, 'cuerpo'), c(-8, 0, -3, 7, 2, 6, 'error')]),
]
ag = dict(GLITCH)
ag.update({
    "placas.ry": "sin(age * 0.05) * 0.15",
    "placas.ty": "sin(age * 0.12) * 0.6",
    "nucleo.sx": "1 + 0.2 * sin(age * 0.3) + if(varb.dolor, 0.5, 0)",
    "nucleo.sy": "1 + 0.2 * sin(age * 0.3) + if(varb.dolor, 0.5, 0)",
    "head.rx": "torad(head_pitch) + if(varb.g1, 0.4 * sin(age * 41), 0)",
    "head.ry": "torad(head_yaw) + if(varb.g1, 0.5 * sin(age * 37), 0)",
    "body.rx": "0.12 + if(varb.g2, 0.08 * sin(age * 43), 0)",
    "body.rz": "if(varb.g2, 0.1 * sin(age * 47), 0)",
    "right_arm.rx": "-0.12 + 0.35 * sin(limb_swing * 0.5) * limb_speed",
    "left_arm.rx": "-0.12 - 0.35 * sin(limb_swing * 0.5) * limb_speed",
    "right_arm.rz": "0.05 + if(varb.g1, 0.25 * sin(age * 43), 0)",
    "left_arm.rz": "-0.05 - if(varb.g2, 0.25 * sin(age * 31), 0)",
    "right_leg.rx": "-0.7 * sin(limb_swing * 0.5) * limb_speed",
    "left_leg.rx": "0.7 * sin(limb_swing * 0.5) * limb_speed",
})
for k, v in vis("varb.g1 || varb.dolor").items(): ag["reb_cabeza." + k] = v
for k, v in vis("varb.g2").items(): ag["fantasma." + k] = v
for k, v in vis("varb.g2 || varb.dolor").items(): ag["reb_torso." + k] = v

def pintor_golem(mm, mat, cara, x, y, w, h, bandas):
    if mat == 'grieta':     # grietas cian que brillan, en zigzag
        if (x + (y // 3) * 2) % 7 == 0 or (x * 3 + y) % 13 == 0: return CIAN, True
        return pintor_glitch(mm, 'cuerpo', cara, x, y, w, h, bandas)
    if mat == 'ojo1':       # un solo ojo blanco enorme, de lado
        if cara == 'frente':
            if 5 <= y <= 6 and 2 <= x <= 5: return BLANCO, True
            if y == 7 and 3 <= x <= 4: return CIAN, True
        return pintor_glitch(mm, 'cuerpo', cara, x, y, w, h, bandas)
    return pintor_glitch(mm, mat, cara, x, y, w, h, bandas)

ag = con_ataques(ag)
base = guardar(g, 'iron_golem2', 'heraldo_quebrado', golem, ag, R, pintor=pintor_golem)
propiedades('iron_golem', 'pattern:Heraldo?del?Eco,?Quebrado')
vista(base, golem, os.path.join(AQUI, 'preview_quebrado.png'), alto=48)
# Sin grietas de gólem normales encima del modelo propio (variante 2 transparente, por nombre)
from PIL import Image
RND = os.path.join(R, 'assets/minecraft/optifine/random/entity/iron_golem')
os.makedirs(RND, exist_ok=True)
for nivel in ('low', 'medium', 'high'):
    Image.new('RGBA', (128, 128), (0, 0, 0, 0)).save(os.path.join(RND, f'iron_golem_crackiness_{nivel}2.png'))
    open(os.path.join(RND, f'iron_golem_crackiness_{nivel}.properties'), 'w').write(
        "textures.1=2\nname.1=pattern:Heraldo?del?Eco,?Quebrado\n")
print('modelos de los jefes listos')
