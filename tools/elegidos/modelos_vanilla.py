"""Modelos con la forma original de Minecraft para el esqueleto wither y el ilusionador.

Fresh Animations reemplaza esos modelos con texturas propias y por eso no se veían las pieles del
Heraldo (fase 1) ni de los Espejos del Eco. Estos .jem usan la geometría y la textura vanilla, así
Entity Texture Features puede aplicar la piel corrupta por nombre. Van en el paquete de prioridad.
Espacio jem: y hacia arriba desde los pies, x espejado; translate = -pivote, cajas absolutas.
Uso: python modelos_vanilla.py <carpeta del paquete>
"""
import json, os, sys

R = sys.argv[1]
C = os.path.join(R, 'assets/minecraft/optifine/cem')
os.makedirs(C, exist_ok=True)

def parte(nombre, pivote, cajas, rotar=None, espejo=False):
    p = {"part": nombre, "id": nombre, "invertAxis": "xy",
         "translate": [-pivote[0], -pivote[1], -pivote[2]], "boxes": cajas}
    if rotar: p["rotate"] = rotar
    if espejo: p["mirrorTexture"] = "u"
    return p

def caja(coords, uv, inflar=0.0):
    b = {"coordinates": coords, "textureOffset": uv}
    if inflar: b["sizeAdd"] = inflar
    return b

esqueleto = {"textureSize": [64, 32], "models": [
    parte("head", (0, 24, 0), [caja([-4, 24, -4, 8, 8, 8], [0, 0])]),
    parte("headwear", (0, 24, 0), [caja([-4, 24, -4, 8, 8, 8], [32, 0], 0.5)]),
    parte("body", (0, 24, 0), [caja([-4, 12, -2, 8, 12, 4], [16, 16])]),
    parte("right_arm", (5, 22, 0), [caja([4, 12, -1, 2, 12, 2], [40, 16])]),
    parte("left_arm", (-5, 22, 0), [caja([-6, 12, -1, 2, 12, 2], [40, 16])], espejo=True),
    parte("right_leg", (2, 12, 0), [caja([1, 0, -1, 2, 12, 2], [0, 16])]),
    parte("left_leg", (-2, 12, 0), [caja([-3, 0, -1, 2, 12, 2], [0, 16])], espejo=True),
]}

ilusionador = {"textureSize": [64, 64], "models": [
    parte("head", (0, 24, 0), [caja([-4, 24, -4, 8, 10, 8], [0, 0]), caja([-1, 23, -6, 2, 4, 2], [24, 0])]),
    parte("headwear", (0, 24, 0), [caja([-4, 22, -4, 8, 12, 8], [32, 0], 0.45)]),
    parte("nose", (0, 26, 0), []),
    parte("body", (0, 24, 0), [caja([-4, 12, -3, 8, 12, 6], [16, 20]), caja([-4, 4, -3, 8, 20, 6], [0, 38], 0.5)]),
    parte("arms", (0, 21, -1), [caja([4, 15, -3, 4, 8, 4], [44, 22]), caja([-8, 15, -3, 4, 8, 4], [44, 22]),
                                caja([-4, 15, -3, 8, 4, 4], [40, 38])], rotar=[42.97, 0, 0]),
    parte("right_arm", (5, 22, 0), [caja([4, 12, -2, 4, 12, 4], [40, 46])]),
    parte("left_arm", (-5, 22, 0), [caja([-8, 12, -2, 4, 12, 4], [40, 46])], espejo=True),
    parte("right_leg", (2, 12, 0), [caja([0, 0, -2, 4, 12, 4], [0, 22])]),
    parte("left_leg", (-2, 12, 0), [caja([-4, 0, -2, 4, 12, 4], [0, 22])], espejo=True),
]}

json.dump(esqueleto, open(os.path.join(C, 'wither_skeleton.jem'), 'w'), indent=1)
json.dump(ilusionador, open(os.path.join(C, 'illusioner.jem'), 'w'), indent=1)
print('modelos vanilla listos')
