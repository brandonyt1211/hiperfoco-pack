"""Genera los guiones de ImmersiveCinematics (formato objects 0.4.0) de «Los Elegidos del Caos»
y los revisa contra las tablas de SCRIPT_FORMAT.md antes de guardarlos.

Uso: python gen_cinematicas.py <carpeta_salida> [SCRIPT_FORMAT.md]
"""
import json, os, re, sys

OUT = sys.argv[1]
FMT = sys.argv[2] if len(sys.argv) > 2 else None

SANT = "@e[type=minecraft:armor_stand,tag=eco_p_santuario,limit=1]"
ARENA = "@e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1]"
LIDER = "@a[tag=eco_lider,limit=1]"
JEFE = "@e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1]"

V = lambda v: {"value": v}
def K(*pares):
    return {"keyframes": [{"time": t, "value": v} for t, v in pares]}

def meta(id_, nombre, desc, **extra):
    m = {"id": id_, "name": nombre, "author": "Kenji_Nak", "description": desc,
         "block_keyboard": True, "block_mouse": True, "block_mob_ai": False,
         "skippable": False, "interruptible": True, "hold_at_end": False,
         "pause_when_game_paused": False, "listener": "player",
         "screen_layers": {"hud.title": True, "hud.subtitle": True}}
    m.update(extra)
    return m

def cam(t0, dur, origen, p0, p1, mira, fov=(70, 70), mira_parte=None, mira_y=0.0, temblor=0.0, id_=None, mira_adelante=0.0):
    """Cámara anclada a una entidad, en el espacio de su mirada: x = adelante, y = arriba, z = derecha."""
    o = {
        "position_mode": V("relative"), "position_space": V("base"),
        "position_origin": V(origen), "facing_source": V("entity"), "facing_entity": V(origen),
        "position.x": K((0, p0[0]), (dur, p1[0])),
        "position.y": K((0, p0[1]), (dur, p1[1])),
        "position.z": K((0, p0[2]), (dur, p1[2])),
        "look_at": V("entity"), "look_at_selector": V(mira),
        "fov": K((0, fov[0]), (dur, fov[1])),
    }
    if mira_parte is not None:
        o["look_at_part.y"] = V(mira_parte)
    if mira_y:
        o["look_at_offset.y"] = V(mira_y)
    if mira_adelante:
        o["look_at_offset.x"] = V(mira_adelante)
        o["look_at_offset.space"] = V("base")
    if temblor:
        o.update({"cam_breath_enabled": V(True), "cam_breath_intensity": V(temblor), "cam_breath_type": V("perlin")})
    c = {"start_time": t0, "duration": dur, "objects": o}
    if id_: c["id"] = id_
    return c

def sub(t0, dur, texto, y=0.86, escala=1.5):
    return {"start_time": t0, "duration": dur, "objects": {
        "layer_type": V("subtitle"), "text": V(texto), "x": V(0.5), "y": V(y),
        "font_scale": V(escala), "z_index": V(100),
        "opacity": K((0, 0.0), (0.4, 1.0), (dur - 0.4, 1.0), (dur, 0.0))}}

def fundido(t0, dur, desde, hasta, color="#000000"):
    return {"start_time": t0, "duration": dur, "objects": {
        "layer_type": V("fade"), "color": V(color), "z_index": V(50),
        "opacity": K((0, desde), (dur, hasta))}}

def destello(t0, dur=0.9, color="#FFFFFF"):
    return {"start_time": t0, "duration": dur, "objects": {
        "layer_type": V("fade"), "color": V(color), "z_index": V(60),
        "opacity": K((0, 0.0), (0.12, 0.85), (dur, 0.0))}}

def franjas(total):
    return {"type": "LETTERBOX", "clips": [{"start_time": 0, "duration": total, "objects": {
        "aspect_ratio": V(2.35), "opacity": K((0, 0.0), (1.2, 1.0), (total - 1.0, 1.0), (total, 0.0))}}]}

def eventos(total, pares):
    return {"type": "EVENT", "clips": [{"start_time": 0, "duration": total, "objects": {
        "command": K(*pares)}}]}

def sonido(s, vol=1.0, tono=1.0, cat="master"):
    return f"/playsound {s} {cat} @s ~ ~ ~ {vol} {tono}"

def solo_lider(cmd):
    return f"/execute if entity @s[tag=eco_lider] run {cmd}"

# ---------------------------------------------------------------- 1) El despertar (Santuario)
T1 = 40
despertar = {
    "meta": meta("despertar", "El día en que los dioses despertaron",
                 "Episodio 1: los diez en el Santuario y la revelación de Kenji_Nak."),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 9, SANT, (28, 22, -18), (16, 9, 6), SANT, (60, 55), mira_y=1.0, temblor=0.02),
            cam(9, 10, SANT, (5, 1.4, -7), (5, 1.4, 7), SANT, (50, 50), mira_y=1.6, temblor=0.03),
            cam(19, 11, LIDER, (9, 0.6, 0), (2.6, 1.5, 0.4), LIDER, (70, 38), mira_parte=88.0),
            cam(30, 10, SANT, (2, 3, 0), (-3, 34, 0), SANT, (70, 75)),
        ]},
        franjas(T1),
        {"type": "OVERLAY", "clips": [
            fundido(0, 2.5, 1.0, 0.0), fundido(38, 2, 0.0, 1.0), destello(19.0),
            sub(1.5, 4, "Hace un par de días que llegaron los diez."),
            sub(6, 3, "Ya conocen el hambre, la noche... y las reglas."),
            sub(10, 4, "Pero nadie les dijo quién las escribe."),
            sub(14.5, 4, "Ni lo que duerme debajo de ellas."),
            sub(21, 4, "Kenji_Nak: Veo que ya se acostumbraron al Santuario."),
            sub(25.5, 4, "Kenji_Nak: Aquí nada les hace daño. Afuera... todo."),
            sub(31, 4, "Kenji_Nak: Y el diamante sigue sellado. No pregunten por qué."),
            sub(35.5, 2.5, "LOS ELEGIDOS DEL CAOS\nEpisodio 1: El día en que los dioses despertaron", y=0.5, escala=2.4),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 19, "duration": 11, "objects": {
                "saturation": K((0, 0.0), (1.0, -0.35)), "contrast": K((0, 0.0), (1.0, 0.25)),
                "exposure": K((0, 0.0), (1.0, -0.1))}},
            {"start_time": 30, "duration": 10, "objects": {"temperature": K((0, 0.0), (3, -0.3))}},
        ]},
        eventos(T1, [
            (0.2, sonido("minecraft:music.overworld.deep_dark", 0.8, 1.0, "music")),
            (0.3, sonido("minecraft:ambient.cave", 1.0, 0.6, "ambient")),
            (9.0, sonido("minecraft:block.bell.resonate", 0.7, 0.5)),
            (19.0, sonido("minecraft:entity.lightning_bolt.thunder", 1.0, 0.7, "weather")),
            (19.1, sonido("minecraft:block.beacon.power_select", 1.0, 0.5)),
            (19.2, solo_lider("execute at @s run particle minecraft:end_rod ~ ~1 ~ 0.6 1.2 0.6 0.05 150 force")),
            (19.3, solo_lider("execute at @s run particle minecraft:end_rod ~ ~10 ~ 0.15 10 0.15 0 300 force")),
            (31.0, sonido("minecraft:block.respawn_anchor.charge", 0.8, 0.5)),
            (35.5, sonido("minecraft:block.end_portal.spawn", 0.7, 0.8)),
        ]),
    ]},
}

# ---------------------------------------------------------------- 2) Historia y aparición del Heraldo del Eco
POLLO = "@e[type=minecraft:zombie,tag=eco_pollo,limit=1]"
CUBO = "@e[type=minecraft:item_display,tag=eco_cubo_error,limit=1]"
ANCLA_F2 = "@e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1]"
T2 = 47
jefe = {
    "meta": meta("jefe_aparicion", "El Heraldo del Eco", "La historia del jefe, el zombi y su aparición.", block_mob_ai=True),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 6.5, ARENA, (22, 16, -18), (18, 12, 12), ARENA, (65, 60), mira_y=0.5, mira_adelante=4.0, temblor=0.02),
            cam(6.5, 7, ARENA, (14, 3, -4), (9, 2, 3), ARENA, (55, 50), mira_y=0.4, mira_adelante=4.0, temblor=0.02),
            cam(13.5, 7, POLLO, (2.4, 0.5, 0.8), (1.6, 0.35, -0.5), POLLO, (50, 42), mira_parte=60.0, temblor=0.04),
            cam(20.5, 5.5, ARENA, (9.5, 0.8, 3), (8, 2.2, 2), ARENA, (60, 52), mira_y=1.8, mira_adelante=4.0, temblor=0.12),
            cam(26, 4, CUBO, (1.8, 0.2, 0.6), (1.3, 0.1, -0.4), CUBO, (45, 38), temblor=0.03),
            cam(30, 3.5, JEFE, (2.2, 1.0, 1.2), (2.6, 1.3, 0.2), JEFE, (55, 50), mira_parte=70.0),
            cam(33.5, 8.5, JEFE, (5, 0.4, 1.5), (2.4, 1.3, 0.6), JEFE, (60, 45), mira_parte=88.0),
            cam(42, 5, JEFE, (1.8, 1.5, 0), (1.5, 1.6, 0), JEFE, (40, 34), mira_parte=90.0, temblor=0.12),
        ]},
        franjas(T2),
        {"type": "OVERLAY", "clips": [
            fundido(0, 1.5, 1.0, 0.0), destello(20.5, 0.5, "#3A2A1E"), destello(26.0, 0.8, "#FF00DC"), destello(30.0, 0.6, "#FFFFFF"),
            sub(0.6, 4.6, "Antes de este mundo existió otro: el Mundo Cero."),
            sub(5.4, 4.4, "Su guardián era el Heraldo, el primero de los elegidos."),
            sub(9.9, 4.3, "Cuando el dios nuevo lo borró todo, el Heraldo no desapareció."),
            sub(14.3, 3.7, "Quedó atrapado bajo la roca... convertido en un error."),
            sub(18.1, 3.6, "Y desde entonces tiene hambre de todo lo que sí existe."),
            sub(23.5, 2.4, "Heraldo del Eco: Algo que existe..."),
            sub(26.6, 3.0, "Heraldo del Eco: ...y ahora no."),
            sub(30.5, 3.0, "Heraldo del Eco: Así se siente ser borrado."),
            sub(34, 3.5, "Heraldo del Eco: ¿Diez? Él siempre elige a diez."),
            sub(38, 3.8, "Heraldo del Eco: Kenji... ¿todavía no les contaste?"),
            sub(42.2, 4.4, "HERALDO DEL ECO\nEl error del Mundo Cero", y=0.45, escala=2.8),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 0, "duration": 13.5, "objects": {"saturation": V(-0.25), "temperature": V(-0.15), "contrast": V(0.1)}},
            {"start_time": 20.5, "duration": 26.5, "objects": {
                "saturation": K((0, 0.0), (1.5, -0.3)), "contrast": K((0, 0.0), (1.5, 0.3)),
                "temperature": K((0, 0.0), (1.5, -0.2))}},
            {"start_time": 26.0, "duration": 1.2, "objects": {"invert": K((0, 0.0), (0.15, 0.8), (0.4, 0.0), (0.6, 0.5), (1.2, 0.0))}},
        ]},
        eventos(T2, [
            (0.2, sonido("minecraft:ambient.cave", 1.0, 0.5, "ambient")),
            (1.0, sonido("minecraft:music.overworld.deep_dark", 0.7, 1.0, "music")),
            (13.6, sonido("minecraft:entity.zombie.ambient", 0.9, 1.6, "hostile")),
            (20.5, sonido("minecraft:entity.warden.emerge", 1.0, 0.7, "hostile")),
            (21.0, sonido("minecraft:entity.wither.spawn", 0.8, 0.7, "hostile")),
            (23.0, sonido("minecraft:entity.zombie.hurt", 1.0, 1.6, "hostile")),
            (26.0, sonido("minecraft:block.beacon.deactivate", 1.0, 1.6)),
            (30.0, sonido("minecraft:entity.zombie_villager.converted", 1.0, 0.5, "hostile")),
            (33.5, sonido("minecraft:entity.warden.heartbeat", 1.0, 0.6, "hostile")),
            (38.0, sonido("minecraft:entity.warden.roar", 1.0, 0.8, "hostile")),
            (42.0, sonido("minecraft:music.dragon", 0.8, 1.0, "music")),
            (42.1, sonido("minecraft:entity.wither.ambient", 1.0, 0.5, "hostile")),
        ]),
    ]},
}

# ---------------------------------------------------------------- 2b) Fase 2: el Heraldo Quebrado (alto de un gólem)
T4 = 15
fase2 = {
    "meta": meta("jefe_fase2", "El Heraldo Quebrado", "Primera fase vencida: el cuerpo se rompe y sale el Heraldo Quebrado.", block_mob_ai=True),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 4.5, ANCLA_F2, (3.4, 1.0, 1.3), (2.6, 1.4, -0.6), ANCLA_F2, (55, 45), mira_y=1.4, temblor=0.08),
            cam(4.5, 5.0, ANCLA_F2, (5.5, 0.4, 3), (4.2, 0.8, 1.6), ANCLA_F2, (62, 66), mira_y=2.2, temblor=0.12),
            cam(9.5, 5.5, ANCLA_F2, (7, 3.5, -5), (6, 2.6, 5), ANCLA_F2, (66, 62), mira_y=1.8, temblor=0.03),
        ]},
        franjas(T4),
        {"type": "OVERLAY", "clips": [
            destello(0.0, 0.6, "#FF00DC"), destello(4.5, 0.9, "#FFFFFF"), destello(9.5, 0.7, "#7FE8FF"),
            sub(0.6, 3.6, "Heraldo del Eco: ¿Creían que esta era mi forma?"),
            sub(6.0, 3.2, "Heraldo del Eco: Ni siquiera he empezado."),
            sub(11.8, 3.0, "FASE 2\nEl Heraldo Quebrado", y=0.42, escala=2.6),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 1.0, "duration": 0.6, "objects": {"invert": K((0, 0.0), (0.15, 0.7), (0.6, 0.0))}},
            {"start_time": 2.5, "duration": 0.6, "objects": {"invert": K((0, 0.0), (0.15, 0.8), (0.6, 0.0))}},
            {"start_time": 4.5, "duration": 1.4, "objects": {
                "invert": K((0, 0.0), (0.25, 0.6), (0.6, 0.0), (0.85, 0.4), (1.4, 0.0)),
                "hue": K((0, 0.0), (0.7, 0.5), (1.4, 0.0))}},
            {"start_time": 5.9, "duration": 9.1, "objects": {"saturation": V(-0.2), "contrast": V(0.25)}},
        ]},
        eventos(T4, [
            (0.1, sonido("minecraft:entity.wither.spawn", 0.8, 1.2, "hostile")),
            (4.5, sonido("minecraft:entity.generic.explode", 1.0, 0.8, "hostile")),
            (5.0, sonido("minecraft:entity.iron_golem.repair", 1.0, 0.5, "hostile")),
            (9.5, sonido("minecraft:entity.iron_golem.attack", 1.0, 0.5, "hostile")),
            (11.8, sonido("minecraft:block.anvil.land", 0.8, 0.5)),
        ]),
    ]},
}

# ---------------------------------------------------------------- 2c) Fase 3: el Heraldo Despierto (titán), vida doble y los Espejos del Eco
fase3 = {
    "meta": meta("jefe_fase3", "El Heraldo Despierto", "Fase final: el Quebrado se rompe, sube el titán con vida doble y libera a los Espejos.", block_mob_ai=True),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 4.5, ANCLA_F2, (3.4, 1.0, 1.3), (2.6, 1.4, -0.6), ANCLA_F2, (55, 45), mira_y=1.4, temblor=0.08),
            cam(4.5, 4.5, ANCLA_F2, (13, 0.6, 5), (15, 1.0, 3), ANCLA_F2, (70, 74), mira_y=7.0, temblor=0.15),
            cam(9, 6, ANCLA_F2, (20, 9, -12), (18, 7, 12), ANCLA_F2, (72, 72), mira_y=5.0, temblor=0.03),
        ]},
        franjas(T4),
        {"type": "OVERLAY", "clips": [
            destello(0.0, 0.6, "#FF00DC"), destello(4.5, 0.9, "#FFFFFF"), destello(9.0, 0.9, "#7FE8FF"),
            sub(0.6, 3.6, "Heraldo del Eco: Ahora... con el doble de todo lo que soy."),
            sub(5.2, 3.6, "Heraldo del Eco: El Mundo Cero me hizo más grande que sus reglas."),
            sub(9.4, 3.0, "Heraldo del Eco: Espejos... despierten."),
            sub(12.4, 2.5, "FASE 3\nEl Heraldo Despierto", y=0.42, escala=2.6),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 1.0, "duration": 0.6, "objects": {"invert": K((0, 0.0), (0.15, 0.7), (0.6, 0.0))}},
            {"start_time": 2.5, "duration": 0.6, "objects": {"invert": K((0, 0.0), (0.15, 0.8), (0.6, 0.0))}},
            {"start_time": 4.5, "duration": 1.6, "objects": {
                "invert": K((0, 0.0), (0.25, 0.7), (0.6, 0.0), (0.85, 0.5), (1.6, 0.0)),
                "hue": K((0, 0.0), (0.8, 0.35), (1.6, 0.0))}},
            {"start_time": 6.1, "duration": 8.9, "objects": {"saturation": V(-0.25), "contrast": V(0.3)}},
        ]},
        eventos(T4, [
            (0.1, sonido("minecraft:entity.wither.spawn", 0.8, 1.2, "hostile")),
            (4.5, sonido("minecraft:entity.generic.explode", 1.0, 0.6, "hostile")),
            (5.0, sonido("minecraft:entity.warden.emerge", 1.0, 0.5, "hostile")),
            (8.6, sonido("minecraft:entity.ender_dragon.growl", 1.0, 0.5, "hostile")),
            (9.2, sonido("minecraft:entity.illusioner.prepare_mirror", 1.0, 0.7, "hostile")),
            (12.4, sonido("minecraft:block.amethyst_block.resonate", 1.0, 0.5)),
        ]),
    ]},
}

# ---------------------------------------------------------------- 3) Victoria (cliffhanger)
T3 = 18
victoria = {
    "meta": meta("jefe_victoria", "El Heraldo cayó", "Final del combate y gancho al episodio 2."),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 9, ARENA, (8, 2, -8), (10, 6, 8), ARENA, (60, 55), mira_y=1.0),
            cam(9, 9, ARENA, (0.5, 4, 0), (0.5, 40, 0), ARENA, (70, 80)),
        ]},
        franjas(T3),
        {"type": "OVERLAY", "clips": [
            destello(0, 1.2), fundido(16.5, 1.5, 0.0, 1.0),
            sub(1, 4, "El Heraldo del Eco cayó."),
            sub(5.5, 4, "Pero el Eco no olvida a quienes lo despiertan."),
            sub(10, 4, "Jugadores en línea: 11", y=0.5, escala=2.4),
            sub(14.5, 2.5, "Continuará...\n(el zombi será recordado)", y=0.5, escala=2.0),
        ]},
        eventos(T3, [
            (0.1, sonido("minecraft:ui.toast.challenge_complete", 1.0, 1.0)),
            (10.0, sonido("minecraft:block.sculk_shrieker.shriek", 1.0, 0.6, "hostile")),
            (14.5, sonido("minecraft:block.end_portal.spawn", 0.6, 0.6)),
        ]),
    ]},
}

# ---------------------------------------------------------------- revisión contra SCRIPT_FORMAT.md
def tablas(fmt):
    txt = open(fmt, encoding='utf-8').read()
    secciones = {}
    for m in re.finditer(r'### 4\.\d (\w+)\n(.*?)(?=\n### |\n## )', txt, re.S):
        campos = {}
        for fila in re.finditer(r'^\| `([^`]+)` \| (\w+) \| (\w+) \| (\w+) \| ([^|]*)\| ([^|]*)\|', m.group(2), re.M):
            campos[fila.group(1)] = {"mode": fila.group(2), "type": fila.group(3),
                                     "enum": [e.strip() for e in fila.group(6).split('/') if e.strip()]}
        secciones[m.group(1)] = campos
    return secciones

META_OK = {"id", "name", "author", "description", "dimension", "base_resolution", "listener", "priority",
           "block_keyboard", "block_mouse", "block_mob_ai", "pause_when_game_paused", "interruptible",
           "play_mode", "skippable", "hold_at_end", "macro_loop", "macro_loop_count", "macro_loop_mode",
           "skip_vote_ratio", "trigger_poll_interval", "screen_layers", "triggers"}
CAPAS = {"hud.hotbar", "hud.crosshair", "hud.health", "hud.experience", "hud.bossbar", "hud.chat",
         "hud.scoreboard", "hud.action_bar", "hud.title", "hud.subtitle", "hud.skip_prompt", "viewmodel",
         "view_bobbing", "screen_effects", "player_model"}
CLIP_OK = {"start_time", "duration", "objects", "loop", "loop_count", "loop_mode", "id", "exit"}

def revisar(script, sch):
    errores = []
    if set(script) - {"meta", "timeline", "clips", "rules", "rule_bindings", "paths"}:
        errores.append("claves de primer nivel desconocidas")
    m = script["meta"]
    if not re.fullmatch(r'[a-zA-Z0-9_]{1,32}', m["id"]): errores.append("meta.id inválido")
    if len(m["name"]) > 50 or len(m["author"]) > 30: errores.append("name/author demasiado largos")
    errores += [f"meta.{k} desconocido" for k in set(m) - META_OK]
    errores += [f"capa {k} desconocida" for k in set(m.get("screen_layers", {})) - CAPAS]
    for i, tr in enumerate(script["timeline"]["tracks"]):
        campos = sch[tr["type"]]
        for j, c in enumerate(tr["clips"]):
            donde = f"tracks[{i}]({tr['type']}).clips[{j}]"
            errores += [f"{donde}: clave {k}" for k in set(c) - CLIP_OK]
            if c["duration"] <= 0 or c["start_time"] < 0: errores.append(f"{donde}: tiempos")
            for ruta, val in c["objects"].items():
                d = campos.get(ruta)
                if not d:
                    errores.append(f"{donde}: campo desconocido {ruta}"); continue
                if "keyframes" in val:
                    if d["mode"] == "VALUE": errores.append(f"{donde}: {ruta} no admite keyframes")
                    ts = [k["time"] for k in val["keyframes"]]
                    if not ts or any(b <= a for a, b in zip(ts, ts[1:])): errores.append(f"{donde}: {ruta} tiempos no crecientes")
                    vals = [k["value"] for k in val["keyframes"]]
                else:
                    vals = [val["value"]]
                for v in vals:
                    tp = d["type"]
                    if tp in ("FLOAT", "NULLABLE_FLOAT") and not isinstance(v, (int, float)): errores.append(f"{donde}: {ruta} debe ser número")
                    if tp == "BOOL" and not isinstance(v, bool): errores.append(f"{donde}: {ruta} debe ser bool")
                    if tp in ("STRING", "REF") and not isinstance(v, str): errores.append(f"{donde}: {ruta} debe ser texto")
                    if tp == "ENUM" and v not in d["enum"]: errores.append(f"{donde}: {ruta}={v} fuera de {d['enum']}")
    return errores

# ---------------------------------------------------------------- Voces (ElevenLabs, ver voces/)
VOCES = {
    "Hace un par de días que llegaron los diez.": "n01",
    "Ya conocen el hambre, la noche... y las reglas.": "n02",
    "Pero nadie les dijo quién las escribe.": "n03",
    "Ni lo que duerme debajo de ellas.": "n04",
    "Antes de este mundo existió otro: el Mundo Cero.": "n05",
    "Su guardián era el Heraldo, el primero de los elegidos.": "n06",
    "Cuando el dios nuevo lo borró todo, el Heraldo no desapareció.": "n07",
    "Quedó atrapado bajo la roca... convertido en un error.": "n08",
    "Y desde entonces tiene hambre de todo lo que sí existe.": "n09",
    "El Heraldo del Eco cayó.": "n10",
    "Pero el Eco no olvida a quienes lo despiertan.": "n11",
    "Kenji_Nak: Veo que ya se acostumbraron al Santuario.": "k01",
    "Kenji_Nak: Aquí nada les hace daño. Afuera... todo.": "k02",
    "Kenji_Nak: Y el diamante sigue sellado. No pregunten por qué.": "k03",
    "Heraldo del Eco: Algo que existe...": "h01",
    "Heraldo del Eco: ...y ahora no.": "h02",
    "Heraldo del Eco: Así se siente ser borrado.": "h03",
    "Heraldo del Eco: ¿Diez? Él siempre elige a diez.": "h04",
    "Heraldo del Eco: Kenji... ¿todavía no les contaste?": "h05",
    "Heraldo del Eco: ¿Creían que esta era mi forma?": "h06",
    "Heraldo del Eco: El Mundo Cero me hizo más grande que sus reglas.": "h07",
    "Heraldo del Eco: Espejos... despierten.": "h08",
    "Heraldo del Eco: Ni siquiera he empezado.": "f2a",
    "Heraldo del Eco: Ahora... con el doble de todo lo que soy.": "f3a",
}
_dur_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voces", "duraciones.json")
DURACIONES = json.load(open(_dur_f)) if os.path.exists(_dur_f) else {}

def con_voces(s):
    """Por cada subtítulo con voz: suena la línea (categoría voz) y el subtítulo dura al menos lo que la voz."""
    pistas = s["timeline"]["tracks"]
    ev = next(t for t in pistas if t["type"] == "EVENT")["clips"][0]["objects"]["command"]["keyframes"]
    usados = {round(k["time"], 2) for k in ev}
    subs = sorted((c for t in pistas for c in t.get("clips", [])
                   if c["objects"].get("layer_type", {}).get("value") == "subtitle"), key=lambda c: c["start_time"])
    for i, c in enumerate(subs):
        vid = VOCES.get(c["objects"]["text"]["value"])
        if not vid:
            continue
        t = c["start_time"]
        while round(t, 2) in usados:
            t += 0.05
        usados.add(round(t, 2))
        ev.append({"time": round(t, 2), "value": sonido(f"elegidos:voz.{vid}", 1.0, 1.0, "voice")})
        d = DURACIONES.get(vid)
        if d:
            sig = subs[i + 1]["start_time"] if i + 1 < len(subs) else s["timeline"].get("duration", 999)
            nueva = round(min(max(c["duration"], d + 0.5), max(c["duration"], sig - t - 0.1)), 2)
            if nueva != c["duration"]:
                op = c["objects"]["opacity"]["keyframes"]
                op[-2]["time"], op[-1]["time"] = round(nueva - 0.4, 2), nueva
                c["duration"] = nueva
            if d > sig - t:
                print(f"aviso: la voz {vid} ({d}s) se cruza con el subtítulo siguiente ({sig - t:.1f}s)")
    ev.sort(key=lambda k: k["time"])
    return s

import copy

def con_borde(s):
    """Subtítulos amarillos con borde negro: el texto va en amarillo (§e) y detrás cuatro copias negras (§0)
    corridas medio píxel de texto hacia cada diagonal, en pistas propias."""
    pistas = s["timeline"]["tracks"]
    con_subs = [t for t in pistas if any(c["objects"].get("layer_type", {}).get("value") == "subtitle" for c in t.get("clips", []))]
    nuevas = []
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        for t in con_subs:
            copia = copy.deepcopy(t)
            copia["clips"] = [c for c in copia["clips"] if c["objects"].get("layer_type", {}).get("value") == "subtitle"]
            for c in copia["clips"]:
                o = c["objects"]
                esc = o["font_scale"]["value"] / 1.5
                o["text"]["value"] = "\n".join("§0" + l for l in o["text"]["value"].split("\n"))
                o["x"]["value"] = round(o["x"]["value"] + dx * 0.0011 * esc, 5)
                o["y"]["value"] = round(o["y"]["value"] + dy * 0.002 * esc, 5)
                o["z_index"]["value"] = 99
            nuevas.append(copia)
    for t in con_subs:
        for c in t["clips"]:
            o = c["objects"]
            if o.get("layer_type", {}).get("value") == "subtitle":
                o["text"]["value"] = "\n".join("§e" + l for l in o["text"]["value"].split("\n"))
    pistas.extend(nuevas)
    return s

for _s in (despertar, jefe, fase2, fase3, victoria):
    con_voces(_s)
    con_borde(_s)

PRUEBA = "@e[type=minecraft:armor_stand,tag=eco_prueba,limit=1]"
JEFE_PRUEBA = "@e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1]"

def version_prueba(s, id_):
    """Misma cinemática, anclada al punto de prueba (donde está quien la prueba) y al jefe de prueba."""
    t = json.dumps(s, ensure_ascii=False)
    t = t.replace(json.dumps(SANT)[1:-1], PRUEBA).replace(json.dumps(ARENA)[1:-1], PRUEBA).replace(json.dumps(JEFE)[1:-1], JEFE_PRUEBA)
    p = json.loads(t)
    p["meta"]["id"] = id_
    p["meta"]["name"] = "Prueba: " + p["meta"]["name"]
    p["meta"]["skippable"] = True
    return p

os.makedirs(OUT, exist_ok=True)
sch = tablas(FMT) if FMT else None
total_err = 0
for nombre, s in (("despertar", despertar), ("jefe_aparicion", jefe), ("jefe_fase2", fase2), ("jefe_fase3", fase3), ("jefe_victoria", victoria),
                  ("prueba_fase2", version_prueba(fase2, "prueba_fase2")),
                  ("prueba_fase3", version_prueba(fase3, "prueba_fase3")),
                  ("prueba_despertar", version_prueba(despertar, "prueba_despertar")),
                  ("prueba_jefe", version_prueba(jefe, "prueba_jefe")),
                  ("prueba_victoria", version_prueba(victoria, "prueba_victoria"))):
    if sch:
        e = revisar(s, sch)
        total_err += len(e)
        for x in e: print(f"[{nombre}] {x}")
    json.dump(s, open(os.path.join(OUT, nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("errores:", total_err)
sys.exit(1 if total_err else 0)
