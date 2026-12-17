"""Herramientas comunes para los modelos «glitch» del Heraldo y sus Espejos (Entity Model Features).

Estilo del tráiler: cuerpo de vacío casi negro, parches de «textura faltante» (damero magenta y negro),
bandas de interferencia cian y magenta, ojos blancos que brillan. Las partes que brillan van también en
la capa emisiva _e de Entity Texture Features.
Espacio jem: y hacia arriba desde los pies, x espejado. Partes de primer nivel: translate = -pivote y cajas
absolutas. Submodelos: translate = pivote relativo al padre y cajas relativas a ese pivote.
"""
import json, os, random
from PIL import Image

MAG, MAG2, NEG = (255, 0, 220, 255), (150, 0, 140, 255), (6, 5, 10, 255)
CIAN, BLANCO = (90, 240, 255, 255), (255, 255, 255, 255)


class Modelo:
    def __init__(self, tam=128, semilla=1):
        self.W = self.H = tam
        self.x = self.y = self.fila = 0
        self.cajas = []
        self.rnd = random.Random(semilla)

    # ------------------------------------------------ UV (formato caja)
    def _lugar(self, w, h, d):
        uw, uh = int(round(2 * (d + w) + 0.49)), int(round(d + h + 0.49))
        if self.x + uw > self.W:
            self.x, self.y, self.fila = 0, self.y + self.fila, 0
        u, v = self.x, self.y
        self.x += uw
        self.fila = max(self.fila, uh)
        assert self.y + uh <= self.H, 'la textura no alcanza'
        return u, v

    def caja(self, x, y, z, w, h, d, mat, inflar=0.0):
        u, v = self._lugar(w, h, d)
        self.cajas.append((u, v, w, h, d, mat))
        b = {"coordinates": [x, y, z, w, h, d], "textureOffset": [u, v]}
        if inflar:
            b["sizeAdd"] = inflar
        return b

    @staticmethod
    def parte(nombre, pivote, cajas, submodelos=None, rotar=None):
        p = {"part": nombre, "id": nombre, "invertAxis": "xy",
             "translate": [-pivote[0], -pivote[1], -pivote[2]], "boxes": cajas}
        if submodelos: p["submodels"] = submodelos
        if rotar: p["rotate"] = rotar
        return p

    @staticmethod
    def sub(id_, desplazamiento, cajas, submodelos=None):
        s = {"id": id_, "invertAxis": "xy", "translate": list(desplazamiento), "boxes": cajas}
        if submodelos: s["submodels"] = submodelos
        return s

    # ------------------------------------------------ pintura
    def pintar_todo(self, pintor):
        base = Image.new('RGBA', (self.W, self.H), (0, 0, 0, 0))
        emi = Image.new('RGBA', (self.W, self.H), (0, 0, 0, 0))
        for (u, v, w, h, d, mat) in self.cajas:
            w, h, d = int(round(w + 0.49)), int(round(h + 0.49)), int(round(d + 0.49))
            caras = {'arriba': (u + d, v, w, d), 'abajo': (u + d + w, v, w, d), 'der': (u, v + d, d, h),
                     'frente': (u + d, v + d, w, h), 'izq': (u + d + w, v + d, d, h), 'atras': (u + 2 * d + w, v + d, w, h)}
            for cara, (x0, y0, cw, ch) in caras.items():
                bandas = {yy: self.rnd.choice((CIAN, MAG)) for yy in range(ch) if self.rnd.random() < 0.12}
                for yy in range(ch):
                    for xx in range(cw):
                        c, b = pintor(self, mat, cara, xx, yy, cw, ch, bandas)
                        if c is None:
                            continue
                        X, Y = x0 + xx, y0 + yy
                        if 0 <= X < self.W and 0 <= Y < self.H:
                            base.putpixel((X, Y), c)
                            if b: emi.putpixel((X, Y), c)
        return base, emi


def vacio(m, lo=6, hi=20):
    v = m.rnd.randint(lo, hi)
    return (v + 3, v, v + 9, 255)


def pintor_glitch(m, mat, cara, x, y, w, h, bandas):
    """Pintura común: vacío negro con interferencias, damero de error y bordes apenas marcados."""
    r = m.rnd
    if mat in ('error', 'nucleo'):
        c = MAG if ((x // 2 if w > 3 else x) + (y // 2 if h > 3 else y)) % 2 == 0 else NEG
        return c, c == MAG
    if mat == 'eco':          # copia fantasma que aparece en los glitches: todo interferencia
        c = (CIAN if (x + y) % 3 else MAG) if r.random() < 0.7 else NEG
        return c, c != NEG
    if mat == 'ojos' and cara == 'frente':
        if y in (3, 4) and x in (1, 2, 5, 6):
            return (BLANCO if (y == 3 and x in (2, 5)) else CIAN), True
        if y == 6 and 2 <= x <= 5:                                 # boca de error
            return (MAG if x % 2 else NEG), x % 2 == 1
    # bandas de interferencia: una fila que se corre con color
    if y in bandas and r.random() < 0.55:
        return bandas[y], True
    # parches de damero de textura faltante
    if r.random() < 0.035:
        return (MAG if (x + y) % 2 == 0 else NEG), (x + y) % 2 == 0
    if x in (0, w - 1) or y in (0, h - 1):
        v = r.randint(22, 32)
        return (v + 10, v - 4, v + 26, 255), False
    return vacio(m), False


def guardar(m, jem_nombre, tex_nombre, modelos, anim, recursos, pintor=pintor_glitch, extra=None):
    modelos[0]["animations"] = [anim]
    jem = {"texture": f"elegidos:textures/entity/{tex_nombre}", "textureSize": [m.W, m.H], "models": modelos}
    if extra: jem.update(extra)
    cem = os.path.join(recursos, 'assets/minecraft/optifine/cem')
    os.makedirs(cem, exist_ok=True)
    json.dump(jem, open(os.path.join(cem, jem_nombre + '.jem'), 'w'), indent=1)
    base, emi = m.pintar_todo(pintor)
    t = os.path.join(recursos, 'assets/elegidos/textures/entity')
    os.makedirs(t, exist_ok=True)
    base.save(os.path.join(t, tex_nombre + '.png'))
    emi.save(os.path.join(t, tex_nombre + '_e.png'))
    return base


def vista(base, modelos, ruta, alto=40, S=14):
    """Vista frontal sin animación, para revisar proporciones."""
    prev = Image.new('RGBA', (int(alto * 1.5) * S, alto * S), (36, 36, 46, 255))
    cx = alto * 0.75
    def dibujar(coords, uv, ox, oy):
        x, y, z, w, h, d = coords; u, v = uv
        wi, hi, di = int(round(w + 0.49)), int(round(h + 0.49)), int(round(d + 0.49))
        cara = base.crop((u + di, v + di, u + di + wi, v + di + hi)).resize((max(1, int(w * S)), max(1, int(h * S))), Image.NEAREST)
        prev.paste(cara, (int((cx - (x + ox + w)) * S), int((alto - 3 - (y + oy + h)) * S)), cara)
    def recorrer(p, ox=0.0, oy=0.0, top=True):
        if not top:
            ox, oy = ox + p["translate"][0], oy + p["translate"][1]
        for b in sorted(p["boxes"], key=lambda b: -b["coordinates"][2]):
            dibujar(b["coordinates"], b["textureOffset"], ox, oy)
        for s in p.get("submodels", []):
            if s["id"].startswith(("reb_", "fantasma")):
                continue
            piv = (-p["translate"][0], -p["translate"][1]) if top else (ox, oy)
            recorrer(s, piv[0], piv[1], top=False)
    for mo in modelos:
        if mo.get("id") in ('arms',):
            continue
        recorrer(mo)
    prev.save(ruta)


# Expresiones de «glitch»: momentos cortos e irregulares en que el modelo tiembla y aparecen copias corridas.
# g1/g2 valen 1 solo unos pocos ticks cada tanto; cada parte usa una mezcla distinta para no moverse a la vez.
GLITCH = {
    "varb.g1": "sin(age * 0.71) * sin(age * 1.93 + 1) > 0.82",
    "varb.g2": "sin(age * 0.53 + 2) * sin(age * 2.37) > 0.86",
    "varb.dolor": "hurt_time > 0",
}


# ------------------------------------------------ Ataques con animación propia
# El servidor avisa qué ataque empieza subiendo la vida máxima del jefe de 600 a 600.N un instante
# (la vida máxima sí llega al cliente). El modelo lee N y anima ese ataque desde que cambió.
#   1 carga del Pulso · 2 golpe del Pulso · 3 tajo tras el salto · 4 invocar ecos · 5 lluvia
#   6 pisotón (levanta la pierna y golpea) · 7 hablar (gestos al decir sus frases) · 8 fase vencida
ATQ_VARS = {
    "var.cod": "floor((max_health - floor(max_health)) * 10 + 0.5)",
    "var.ini": "if(var.cod != var.ant, age, var.ini)",
    "var.ant": "var.cod",
    "var.t": "age - var.ini",
}
SUBE = "min(var.t / 6, 1)"
POSES = {
    1: {"right_arm.rx": "-2.7 * min(var.t / 6, 1) + 0.06 * sin(age * 45)", "left_arm.rx": "-2.7 * min(var.t / 6, 1) - 0.06 * sin(age * 45)",
        "right_arm.rz": "0.35", "left_arm.rz": "-0.35", "head.rx": "-0.45", "body.rx": "-0.12"},
    2: {"right_arm.rx": "-2.7 + 2.2 * min(var.t / 3, 1)", "left_arm.rx": "-2.7 + 2.2 * min(var.t / 3, 1)",
        "right_arm.rz": "0.1", "left_arm.rz": "-0.1", "head.rx": "0.35", "body.rx": "0.4 * min(var.t / 3, 1)"},
    3: {"right_arm.rx": "-1.5", "right_arm.ry": "1.3 - 2.6 * min(var.t / 5, 1)", "left_arm.rx": "-0.4",
        "body.ry": "0.5 - 1.0 * min(var.t / 5, 1)", "head.rx": "0.2"},
    4: {"right_arm.rz": f"1.5 * {SUBE}", "left_arm.rz": f"-1.5 * {SUBE}", "right_arm.rx": "-0.3", "left_arm.rx": "-0.3",
        "head.rx": "-0.6", "body.rx": "-0.2"},
    5: {"right_arm.rx": f"-3.0 * {SUBE}", "left_arm.rx": f"-3.0 * {SUBE}", "right_arm.rz": "0.25", "left_arm.rz": "-0.25",
        "head.rx": "-0.8"},
    6: {"right_leg.rx": "if(var.t < 14, -1.3 * min(var.t / 8, 1), -1.3 * max(1 - (var.t - 14) / 2, 0))",
        "body.rx": "if(var.t < 14, -0.18, 0.3)", "right_arm.rz": "if(var.t < 14, 0.5, 0.2)", "left_arm.rz": "if(var.t < 14, -0.5, -0.2)",
        "right_arm.rx": "if(var.t < 14, -0.6, 0.2)", "left_arm.rx": "if(var.t < 14, -0.6, 0.2)"},
    7: {"right_arm.rx": "-0.9 + 0.25 * sin(age * 0.45)", "right_arm.rz": "0.25", "head.rx": "0.12 * sin(age * 0.6)"},
    # 8 fase vencida: se dobla hacia delante, la cabeza cae, los brazos cuelgan y todo tiembla a tirones
    8: {"body.rx": "0.55 * min(var.t / 8, 1) + 0.06 * sin(age * 39)", "head.rx": "0.8 * min(var.t / 8, 1) + 0.15 * sin(age * 31)",
        "head.rz": "0.25 * sin(age * 23)", "right_arm.rx": "0.35 + 0.1 * sin(age * 41)", "left_arm.rx": "0.35 - 0.1 * sin(age * 37)",
        "right_arm.rz": "0.2 + 0.12 * sin(age * 29)", "left_arm.rz": "-0.2 - 0.12 * sin(age * 33)",
        "right_leg.rx": "-0.25 * min(var.t / 8, 1)", "left_leg.rx": "0.2 * min(var.t / 8, 1)"},
}


def con_ataques(anim, extra_cond=None):
    """Mezcla las poses de ataque sobre las animaciones normales. Devuelve un dict nuevo con las variables primero."""
    nuevo = {k: v for k, v in anim.items() if k.startswith(("var", "varb"))}
    nuevo.update(ATQ_VARS)
    claves = [k for k in anim if not k.startswith(("var", "varb"))]
    for p in POSES.values():
        for k in p:
            if k not in claves:
                claves.append(k)
    for k in claves:
        base = anim.get(k, k)   # sin animación propia: el valor que ya trae (la animación normal del juego)
        expr = base
        for cod in sorted(POSES, reverse=True):
            if k in POSES[cod]:
                expr = f"if(var.cod == {cod}, {POSES[cod][k]}, {expr})"
        nuevo[k] = expr
    return nuevo
