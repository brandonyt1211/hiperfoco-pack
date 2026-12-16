"""Modelo propio del Heraldo Despierto (fase 2) para Entity Model Features: giant.jem + textura.

Diseño original: titán de la corrupción del Mundo Cero. Piernas gruesas, torso ancho con hombreras,
brazos largos que llegan al suelo con puños de cubo error, núcleo de cubo error en el pecho que late,
púas en la espalda, cabeza con ojos brillantes y una corona de cubos error que gira, y un anillo de
cubos que orbita el torso. Unidades: píxeles del modelo (el gigante se dibuja 6 veces más grande).
Espacio jem: y hacia arriba desde los pies, x espejado. Partes de primer nivel: translate = -pivote y
cajas en coordenadas absolutas. Submodelos: translate = posición del pivote relativa al padre y cajas
relativas a ese pivote.
Uso: python modelo_titan.py <carpeta recursos>
"""
import json, os, random, sys
from PIL import Image

R = sys.argv[1]
TEX_W = TEX_H = 128
MAG, MAG2, NEG = (255, 0, 220, 255), (176, 0, 160, 255), (8, 6, 12, 255)
BLANCO, CIAN = (255, 255, 255, 255), (120, 235, 255, 255)

# ------------------------------------------------ empaquetado de UV (formato caja)
class Empaque:
    def __init__(self):
        self.x = self.y = self.fila = 0
    def lugar(self, w, h, d):
        uw, uh = 2 * (d + w), d + h
        uw, uh = int(round(uw + 0.49)), int(round(uh + 0.49))
        if self.x + uw > TEX_W:
            self.x, self.y, self.fila = 0, self.y + self.fila, 0
        u, v = self.x, self.y
        self.x += uw
        self.fila = max(self.fila, uh)
        assert self.y + uh <= TEX_H, 'la textura no alcanza'
        return u, v

EMP = Empaque()
CAJAS = []   # (u, v, w, h, d, material)

def caja(x, y, z, w, h, d, material):
    u, v = EMP.lugar(w, h, d)
    CAJAS.append((u, v, w, h, d, material))
    return {"coordinates": [x, y, z, w, h, d], "textureOffset": [u, v]}

def parte(nombre, pivote, cajas, submodelos=None):
    p = {"part": nombre, "id": nombre, "invertAxis": "xy",
         "translate": [-pivote[0], -pivote[1], -pivote[2]], "boxes": cajas}
    if submodelos: p["submodels"] = submodelos
    return p

def sub(id_, desplazamiento, cajas, submodelos=None):
    s = {"id": id_, "invertAxis": "xy", "translate": list(desplazamiento), "boxes": cajas}
    if submodelos: s["submodels"] = submodelos
    return s

# ------------------------------------------------ geometría
pierna = lambda sx: [caja(sx * 4 - 3, 0, -3, 6, 10, 6, 'armadura'),
                     caja(sx * 4 - 3.5, 4, -3.6, 7, 3, 7, 'error')]          # rodillera de error
cuerpo = [
    caja(-7, 10, -4, 14, 12, 8, 'armadura'),           # torso
    caja(-5, 8, -3, 10, 3, 6, 'hueso'),                # cintura
    caja(-9.5, 19, -4.5, 5, 4, 9, 'armadura'),         # hombrera derecha
    caja(4.5, 19, -4.5, 5, 4, 9, 'armadura'),          # hombrera izquierda
    caja(-1, 13, 4, 2, 8, 3, 'hueso'),                 # columna
    caja(-4, 18, 4, 2, 3, 4, 'error'),                 # púas de la espalda
    caja(2, 18, 4, 2, 3, 4, 'error'),
    caja(-1, 21, 4, 2, 4, 4, 'error'),
]
nucleo = sub("nucleo", [0, -6, -4.5], [caja(-2, -2, -2, 4, 4, 4, 'nucleo')])
orbita = sub("orbita", [0, -6, 0], [caja(10, 0, -1, 2, 2, 2, 'nucleo'), caja(-12, 2, -1, 2, 2, 2, 'nucleo'),
                                    caja(-1, -2, 10, 2, 2, 2, 'nucleo'), caja(-1, 3, -12, 2, 2, 2, 'nucleo')])
cabeza = [caja(-4, 22, -4.5, 8, 8, 8, 'cabeza'), caja(-4.5, 22, -5, 9, 2, 1, 'hueso')]   # cabeza y mandíbula
corona = sub("corona", [0, 10, 0], [caja(-5.5, 0, -0.75, 1.5, 1.5, 1.5, 'nucleo'), caja(4, 0.5, -0.75, 1.5, 1.5, 1.5, 'nucleo'),
                                    caja(-0.75, 1, -5.5, 1.5, 1.5, 1.5, 'nucleo'), caja(-0.75, -0.5, 4, 1.5, 1.5, 1.5, 'nucleo'),
                                    caja(-1, 2.5, -1, 2, 2, 2, 'nucleo')])
brazo = lambda sx: [caja(sx * 10.5 - 2.5, 5, -2.5, 5, 16, 5, 'armadura'),
                    caja(sx * 10.5 - 3.5, 12, -3, 7, 2, 6, 'error'),        # brazalete
                    caja(sx * 10.5 - 3.5, -1, -3.5, 7, 6, 7, 'error')]      # puño de cubo error

modelos = [
    parte("head", (0, 22, 0), cabeza, [corona]),
    parte("headwear", (0, 22, 0), []),
    parte("body", (0, 22, 0), cuerpo, [nucleo, orbita]),
    parte("right_arm", (10.5, 20.5, 0), brazo(1)),
    parte("left_arm", (-10.5, 20.5, 0), brazo(-1)),
    parte("right_leg", (4, 10, 0), pierna(1)),
    parte("left_leg", (-4, 10, 0), pierna(-1)),
]
modelos[0]["animations"] = [{
    "corona.ry": "age * 0.08",
    "corona.rx": "sin(age * 0.05) * 0.15",
    "nucleo.ry": "age * 0.05",
    "orbita.ry": "-age * 0.045",
    "orbita.rx": "sin(age * 0.03) * 0.25",
    # Arrodillado (derrota): el Heraldo vencido se invoca con vida máxima 7; solo esa copia adopta la pose.
    "varb.rendido": "max_health > 6.5 && max_health < 7.5",
    "right_arm.rx": "if(varb.rendido, -0.55 + sin(age * 0.2) * 0.03, -0.15 + sin(age * 0.06) * 0.06 + sin(limb_swing * 0.6662) * 0.5 * limb_speed)",
    "left_arm.rx": "if(varb.rendido, -0.35 - sin(age * 0.2) * 0.03, -0.15 - sin(age * 0.06) * 0.06 - sin(limb_swing * 0.6662) * 0.5 * limb_speed)",
    "right_arm.rz": "if(varb.rendido, 0.18, 0.08)",
    "left_arm.rz": "if(varb.rendido, -0.18, -0.08)",
    "right_leg.rx": "if(varb.rendido, -1.25, cos(limb_swing * 0.6662) * 1.4 * limb_speed)",
    "left_leg.rx": "if(varb.rendido, 1.25, cos(limb_swing * 0.6662 + 3.1416) * 1.4 * limb_speed)",
    "body.rx": "if(varb.rendido, 0.28 + sin(age * 0.2) * 0.015, sin(age * 0.06) * 0.02)",
    "head.rx": "if(varb.rendido, 0.6, torad(head_pitch))",
    "nucleo.sx": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(hurt_time > 0, 0.3, 0))",
    "nucleo.sy": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(hurt_time > 0, 0.3, 0))",
    "nucleo.sz": "if(varb.rendido, 0.6 + 0.25 * sin(age * 0.9), 1 + 0.12 * sin(age * 0.3) + if(hurt_time > 0, 0.3, 0))",
}]
jem = {"texture": "elegidos:textures/entity/heraldo_despierto", "textureSize": [TEX_W, TEX_H], "models": modelos}

carpeta = os.path.join(R, 'assets/minecraft/optifine/cem')
os.makedirs(carpeta, exist_ok=True)
json.dump(jem, open(os.path.join(carpeta, 'giant.jem'), 'w'), indent=1)

# ------------------------------------------------ textura
rnd = random.Random(7)
base = Image.new('RGBA', (TEX_W, TEX_H), (0, 0, 0, 0))
emi = Image.new('RGBA', (TEX_W, TEX_H), (0, 0, 0, 0))
def px(x, y, c, brilla=False):
    if 0 <= x < TEX_W and 0 <= y < TEX_H:
        base.putpixel((x, y), c)
        if brilla: emi.putpixel((x, y), c)
def oscuro(lo=18, hi=36):
    v = rnd.randint(lo, hi); return (v + 6, v - 2, v + 14, 255)

def pintar(cara, x, y, w, h, mat):
    if mat == 'error' or mat == 'nucleo':
        c = MAG if ((x // 2 if w > 4 else x) + (y // 2 if h > 4 else y)) % 2 == 0 else NEG
        return c, c == MAG
    if mat == 'hueso':
        v = rnd.randint(54, 76); return (v, v - 4, v + 8, 255), False
    if mat == 'cabeza' and cara == 'frente':
        if y in (3, 4) and x in (1, 2, 5, 6): return (BLANCO if y == 3 and x in (2, 5) else MAG), True
        if y == 6 and 1 <= x <= 6: return (MAG if x % 2 else NEG), x % 2 == 1
        if x == 4 and y < 3: return MAG2, True
        return oscuro(), False
    # armadura: placas oscuras con borde claro y venas de energía magenta
    if x == 0 or y == 0 or x == w - 1 or y == h - 1:
        v = rnd.randint(52, 64); return (v + 8, v - 4, v + 20, 255), False
    if cara == 'frente' and w >= 6 and x == w // 2 and y % 4 != 0: return MAG2, True
    if cara in ('der', 'izq') and h >= 8 and y == h // 2: return MAG2, True
    if rnd.random() < 0.035: return MAG, True
    return oscuro(14, 30), False

for (u, v, w, h, d, mat) in CAJAS:
    w, h, d = int(round(w + 0.49)), int(round(h + 0.49)), int(round(d + 0.49))
    caras = {'arriba': (u + d, v, w, d), 'abajo': (u + d + w, v, w, d), 'der': (u, v + d, d, h),
             'frente': (u + d, v + d, w, h), 'izq': (u + d + w, v + d, d, h), 'atras': (u + 2 * d + w, v + d, w, h)}
    for cara, (x0, y0, cw, ch) in caras.items():
        for y in range(ch):
            for x in range(cw):
                c, b = pintar(cara, x, y, cw, ch, mat)
                px(x0 + x, y0 + y, c, b)

t = os.path.join(R, 'assets/elegidos/textures/entity')
os.makedirs(t, exist_ok=True)
base.save(os.path.join(t, 'heraldo_despierto.png'))
emi.save(os.path.join(t, 'heraldo_despierto_e.png'))

# ------------------------------------------------ vista previa frontal (sin animación) para revisar proporciones
S = 14
prev = Image.new('RGBA', (60 * S, 40 * S), (36, 36, 46, 255))
def dibujar(coords, uv, ox=0.0, oy=0.0):
    x, y, z, w, h, d = coords; u, v = uv
    wi, hi, di = int(round(w + 0.49)), int(round(h + 0.49)), int(round(d + 0.49))
    cara = base.crop((u + di, v + di, u + di + wi, v + di + hi)).resize((max(1, int(w * S)), max(1, int(h * S))), Image.NEAREST)
    X = int((30 - (x + ox + w)) * S); Y = int((37 - (y + oy + h)) * S)
    prev.paste(cara, (X, Y), cara)
def recorrer(p, ox=0.0, oy=0.0, top=True):
    if not top:
        ox, oy = ox + p["translate"][0], oy + p["translate"][1]
    for b in sorted(p["boxes"], key=lambda b: -b["coordinates"][2]):
        dibujar(b["coordinates"], b["textureOffset"], ox, oy)
    for s in p.get("submodels", []):
        piv = (-p["translate"][0], -p["translate"][1]) if top else (ox, oy)
        recorrer(s, piv[0], piv[1], top=False)
for m in modelos:
    recorrer(m)
prev.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview_titan.png'))
print('cajas', len(CAJAS), 'filas usadas hasta v =', EMP.y + EMP.fila)
