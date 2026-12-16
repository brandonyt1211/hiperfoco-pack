"""Texturas originales de «Los Elegidos del Caos» (para Entity Texture Features, por nombre).

- wither_skeleton2: Heraldo del Eco, fase 1 (sencillo: hueso oscuro, solo los ojos brillan)
- zombie2: Heraldo del Eco, Despierto, fase 2 (forma gigante, corrupción completa)
- illusioner2: Espejo del Eco (misma piel corrupta, fragmentos de espejo)
- cubo_error: el cubo de textura faltante
Cada una con su capa emisiva _e (solo lo que brilla en la oscuridad).
Uso: python texturas.py <carpeta recursos>
"""
import os, random, sys
from PIL import Image

R = sys.argv[1]
MAG, MAG2, NEG = (255, 0, 220, 255), (176, 0, 160, 255), (8, 6, 12, 255)
CIAN = (120, 235, 255, 255)
BLANCO = (255, 255, 255, 255)


class Lienzo:
    def __init__(self, w, h, semilla):
        self.b = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.e = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.r = random.Random(semilla)

    def px(self, x, y, c, brilla=False):
        self.b.putpixel((x, y), c)
        if brilla: self.e.putpixel((x, y), c)

    def caja(self, u, v, w, h, d, pintor):
        """Pinta las 6 caras del UV de un cubo de Minecraft. pintor(cara, x, y, ancho, alto) -> color/None."""
        caras = {'arriba': (u + d, v, w, d), 'abajo': (u + d + w, v, w, d), 'der': (u, v + d, d, h),
                 'frente': (u + d, v + d, w, h), 'izq': (u + d + w, v + d, d, h), 'atras': (u + 2 * d + w, v + d, w, h)}
        for cara, (x0, y0, cw, ch) in caras.items():
            for y in range(ch):
                for x in range(cw):
                    c = pintor(cara, x, y, cw, ch)
                    if c is None: continue
                    brilla = isinstance(c, tuple) and len(c) == 5
                    self.px(x0 + x, y0 + y, c[:4], brilla)

    def guardar(self, carpeta, nombre):
        os.makedirs(carpeta, exist_ok=True)
        self.b.save(os.path.join(carpeta, nombre + '.png'))
        self.e.save(os.path.join(carpeta, nombre + '_e.png'))


def ruido(r, lo, hi, tinte=(0, 0, 0)):
    v = r.randint(lo, hi)
    return (max(0, min(255, v + tinte[0])), max(0, min(255, v + tinte[1])), max(0, min(255, v + tinte[2])), 255)

G = lambda c: c + (1,)  # marca de "brilla"


# ------------------------------------------------ fase 1: esqueleto sencillo (64x32)
L = Lienzo(64, 32, 1)
hueso = lambda: ruido(L.r, 58, 84, (2, -2, 6))
def cabeza1(cara, x, y, w, h):
    if cara == 'frente':
        if y == 3 and x in (1, 2, 5, 6): return NEG
        if y == 3 and x in (2, 5): return G(MAG2)
        if y == 6 and 2 <= x <= 5: return NEG if x % 2 else (40, 38, 46, 255)
    return hueso()
L.caja(0, 0, 8, 8, 8, cabeza1)
def cuerpo1(cara, x, y, w, h):
    if cara == 'frente' and y in (1, 3, 5, 7) and 1 <= x <= 6: return (92, 88, 100, 255)
    if cara == 'frente' and x in (3, 4): return (70, 66, 78, 255)
    if cara == 'frente' and (x, y) == (4, 4): return G(MAG2)
    return (24, 22, 30, 255) if cara in ('frente', 'atras') else hueso()
L.caja(16, 16, 8, 12, 4, cuerpo1)
L.caja(40, 16, 2, 12, 2, lambda *a: hueso())
L.caja(0, 16, 2, 12, 2, lambda *a: hueso())
L.guardar(os.path.join(R, 'assets/minecraft/optifine/random/entity/skeleton'), 'wither_skeleton2')

# ------------------------------------------------ fase 2: gigante corrupto (zombie, 64x64)
Z = Lienzo(64, 64, 2)
oscuro = lambda: ruido(Z.r, 18, 34, (4, -2, 10))
def damero(x, y): return G(MAG) if (x + y) % 2 == 0 else NEG
def cabeza2(cara, x, y, w, h):
    if cara == 'frente':
        if x < 4: return damero(x, y)                 # mitad izquierda: textura faltante
        if y == 3 and x == 5: return G(BLANCO)
        if y == 3 and x == 6: return G(MAG)
        if y == 4 and x in (5, 6): return G(MAG2)
        if y == 6 and 4 <= x <= 7: return G(MAG) if x % 2 == 0 else NEG
        return oscuro()
    if cara == 'arriba' and (x + y) % 3 == 0: return G(MAG2)
    if Z.r.random() < 0.08: return G(MAG2)
    return oscuro()
Z.caja(0, 0, 8, 8, 8, cabeza2)
def corona(cara, x, y, w, h):                          # capa exterior: puntas y pixeles sueltos
    if cara == 'arriba' and (x, y) in ((1, 1), (3, 2), (6, 1), (4, 5)): return G(MAG)
    if cara in ('der', 'izq', 'atras', 'frente') and y == 0 and x % 3 == 1: return G(MAG)
    return None
Z.caja(32, 0, 8, 8, 8, corona)
def cuerpo2(cara, x, y, w, h):
    if cara == 'frente':
        if 2 <= x <= 5 and 3 <= y <= 6: return damero(x, y)   # nucleo: el cubo error absorbido
        if x in (1, 6) and y % 2 == 0: return G(MAG2)
        if y in (9, 10) and x % 2 == 0: return G(MAG2)
    if cara == 'atras' and x in (3, 4): return G(MAG2) if y % 2 else NEG
    if Z.r.random() < 0.06: return G(MAG2)
    return oscuro()
Z.caja(16, 16, 8, 12, 4, cuerpo2)
def extremidad(cara, x, y, w, h):
    if y in (4, 5) and cara in ('frente', 'der', 'izq', 'atras'): return damero(x, y)   # articulaciones de error
    if y == 11 and cara != 'arriba': return G(MAG2)
    if cara == 'frente' and x == 1 and y % 3 == 0: return G(MAG)
    return oscuro()
for (u, v) in ((40, 16), (32, 48), (0, 16), (16, 48)):
    Z.caja(u, v, 4, 12, 4, extremidad)
Z.guardar(os.path.join(R, 'assets/minecraft/optifine/random/entity/zombie'), 'zombie2')

# ------------------------------------------------ Espejo del Eco (illager, 64x64)
I = Lienzo(64, 64, 3)
tunica = lambda: ruido(I.r, 22, 38, (10, -4, 16))
piel = lambda: ruido(I.r, 60, 78, (6, 0, 14))
def cabeza3(cara, x, y, w, h):
    if cara == 'frente':
        if x < 3 and y >= 4: return damero(x, y)
        if y == 4 and x in (2, 5): return G(CIAN)
        if y == 4 and x in (1, 6): return NEG
        if y == 8 and 2 <= x <= 5: return NEG
        if y < 2: return tunica()                         # flequillo
        return piel()
    if y < 3: return tunica()
    return piel()
I.caja(0, 0, 8, 10, 8, cabeza3)
I.caja(24, 0, 2, 4, 2, lambda c, x, y, w, h: (34, 30, 44, 255))   # nariz
def tunica3(cara, x, y, w, h):
    if cara == 'frente' and x in (3, 4): return G(MAG2) if y % 3 == 0 else NEG
    if (x + 2 * y) % 11 == 0 and y % 2 == 0: return G(CIAN)   # fragmentos de espejo
    if cara == "frente" and y in (5, 6) and 1 <= x <= 6: return damero(x, y)   # cinturón de error
    if y == h - 1: return G(MAG)
    return tunica()
I.caja(16, 20, 8, 12, 6, tunica3)   # cuerpo
I.caja(0, 38, 8, 20, 6, tunica3)    # túnica larga
def brazo3(cara, x, y, w, h):
    if y == h - 2: return G(MAG2)
    if cara == 'frente' and x == 1 and y % 4 == 1: return G(CIAN)
    return tunica()
I.caja(44, 22, 4, 8, 4, brazo3)     # brazos cruzados
I.caja(40, 38, 8, 4, 4, brazo3)
I.caja(40, 46, 4, 12, 4, brazo3)    # brazos sueltos (al lanzar hechizos)
I.caja(0, 22, 4, 12, 4, lambda c, x, y, w, h: NEG if y > 9 else tunica())   # piernas
I.guardar(os.path.join(R, 'assets/minecraft/optifine/random/entity/illager'), 'illusioner2')

# ------------------------------------------------ cubo error (16x16, la textura faltante clásica)
C = Image.new('RGBA', (16, 16))
for y in range(16):
    for x in range(16):
        C.putpixel((x, y), MAG if ((x // 8) + (y // 8)) % 2 == 0 else (0, 0, 0, 255))
os.makedirs(os.path.join(R, 'assets/elegidos/textures/item'), exist_ok=True)
C.save(os.path.join(R, 'assets/elegidos/textures/item/cubo_error.png'))

# vista previa para revisar
prev = Image.new('RGBA', (64 * 8 * 3 + 40, 64 * 8), (40, 40, 48, 255))
for i, (img, w, h) in enumerate(((L.b, 64, 32), (Z.b, 64, 64), (I.b, 64, 64))):
    g = img.resize((w * 8, h * 8), Image.NEAREST)
    prev.paste(g, (i * (64 * 8 + 20), 0), g)
prev.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview_texturas.png'))
print('ok')
