"""Genera la textura del Heraldo del Eco (sobre el modelo de esqueleto, 64x32)
y su capa emisiva (_e) para Entity Texture Features. Diseño original."""
import random, sys, os
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
random.seed(879)
W, H = 64, 32
base = Image.new('RGBA', (W, H), (0, 0, 0, 0))
emi = Image.new('RGBA', (W, H), (0, 0, 0, 0))
MAG = (255, 0, 220, 255)
MAG2 = (190, 0, 170, 255)
NEG = (8, 6, 12, 255)

def hueso(x, y):  # hueso oscuro con ruido
    v = random.randint(30, 52)
    return (v, v - 6, v + 8, 255)

def rect(x0, y0, w, h, fn=hueso):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            base.putpixel((x, y), fn(x, y))

def glow(x, y, c=MAG):
    base.putpixel((x, y), c); emi.putpixel((x, y), c)

# ---- cabeza (0,0) cubo 8x8x8: rellena todo el bloque de caras
rect(0, 0, 32, 16)
# borra las esquinas que no son caras (no se ven, pero quedan limpias)
for (x0, y0) in [(0, 0), (24, 0)]:
    for y in range(y0, y0 + 8):
        for x in range(x0, x0 + 8):
            base.putpixel((x, y), (0, 0, 0, 0))
# cara frontal (8,8)-(16,16): mitad izquierda corrompida (damero magenta/negro)
for y in range(8, 16):
    for x in range(8, 12):
        c = MAG if ((x // 1 + y // 1) % 2 == 0) else NEG
        if c == MAG: glow(x, y)
        else: base.putpixel((x, y), c)
# mitad derecha: craneo oscuro con grietas
for y in range(8, 16):
    for x in range(12, 16):
        base.putpixel((x, y), hueso(x, y))
# cuencas y ojos
for (x, y) in [(9, 11), (10, 11), (13, 11), (14, 11)]:
    base.putpixel((x, y), NEG)
glow(10, 11, (255, 255, 255, 255)); glow(13, 11)
glow(14, 11, MAG2)
# boca: dientes partidos
for x in range(10, 15):
    base.putpixel((x, 14), NEG if x % 2 else (70, 64, 78, 255))
# grieta magenta que baja por la frente
for (x, y) in [(12, 8), (12, 9), (13, 10), (12, 12), (13, 13)]:
    glow(x, y, MAG2)
# laterales y nuca: grietas sueltas
for _ in range(10):
    x = random.choice(list(range(0, 8)) + list(range(16, 32))); y = random.randint(8, 15)
    glow(x, y, MAG2)
# coronilla: tres puntas brillantes
for x in (9, 12, 14):
    glow(x, 2, MAG); glow(x, 3, MAG2)

# ---- cuerpo (16,16) 8x12x4
rect(16, 16, 24, 16)
for (x0, y0) in [(16, 16), (36, 16)]:
    for y in range(y0, y0 + 4):
        for x in range(x0, x0 + 4):
            base.putpixel((x, y), (0, 0, 0, 0))
# costillas en el frente (20,20)-(28,32)
for y in range(20, 32):
    for x in range(20, 28):
        if y in (21, 23, 25, 27) and 21 <= x <= 26:
            base.putpixel((x, y), (78, 72, 88, 255))
        elif x in (23, 24):
            base.putpixel((x, y), (60, 55, 70, 255))
        else:
            base.putpixel((x, y), NEG)
# nucleo del Eco en el pecho
for (x, y) in [(23, 24), (24, 24), (23, 25), (24, 25)]:
    glow(x, y)
for (x, y) in [(22, 24), (25, 25), (23, 23), (24, 26)]:
    glow(x, y, MAG2)
# espalda: columna con damero
for y in range(20, 32):
    for x in (35, 36):
        if y % 2: glow(x, y, MAG2)

# ---- brazos (40,16) y piernas (0,16): 2x12x2 (16x16 con caras)
for x0 in (40, 0):
    rect(x0, 16, 16, 16)
    for (ax, ay) in [(x0, 16), (x0 + 8, 16)]:
        for y in range(ay, ay + 2):
            for x in range(ax, ax + 2):
                base.putpixel((x, y), (0, 0, 0, 0))
    for x in range(x0, x0 + 8):          # articulaciones brillantes
        glow(x, 24, MAG2)
        if x0 == 40:
            glow(x, 29, MAG2)
    for y in range(18, 30):              # damero en la cara frontal
        if (y % 3) == 0:
            glow(x0 + 2, y, MAG)

base.save(os.path.join(OUT, 'wither_skeleton2.png'))
emi.save(os.path.join(OUT, 'wither_skeleton2_e.png'))
big = Image.new('RGBA', (W * 10, H * 10 * 2), (40, 40, 48, 255))
big.paste(base.resize((W * 10, H * 10), Image.NEAREST), (0, 0), base.resize((W * 10, H * 10), Image.NEAREST))
big.paste(emi.resize((W * 10, H * 10), Image.NEAREST), (0, H * 10), emi.resize((W * 10, H * 10), Image.NEAREST))
big.save(os.path.join(OUT, '..', 'preview_textura.png') if OUT != '.' else 'preview_textura.png')
print('ok')
