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
            sub(1.5, 4, "Cada mundo empieza igual. Una semilla. Un amanecer."),
            sub(6, 3, "Y alguien que decide las reglas."),
            sub(10, 4, "Hoy llegan diez."),
            sub(14.5, 4, "Creen que vienen a jugar."),
            sub(21, 4, "Kenji_Nak: Bienvenidos al Santuario."),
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

# ---------------------------------------------------------------- 2) Aparición del Heraldo del Eco
T2 = 25
jefe = {
    "meta": meta("jefe_aparicion", "El Heraldo del Eco", "Presentación del jefe en la arena.", block_mob_ai=True),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 2.2, ARENA, (16, 13, -14), (15, 10, -6), ARENA, (65, 62), mira_y=0.5, mira_adelante=4.0, temblor=0.03),
            cam(2.2, 4.8, ARENA, (9, 0.6, 5), (8, 1.8, 3), ARENA, (55, 48), mira_y=1.2, mira_adelante=4.0, temblor=0.10),
            cam(7, 8, JEFE, (5, 0.4, 1.5), (2.4, 1.3, 0.6), JEFE, (60, 45), mira_parte=88.0),
            cam(15, 6, ARENA, (-14, 6, 3), (-17, 11, -3), JEFE, (70, 70), mira_parte=60.0, temblor=0.04),
            cam(21, 4, JEFE, (1.8, 1.5, 0), (1.5, 1.6, 0), JEFE, (40, 34), mira_parte=90.0, temblor=0.12),
        ]},
        franjas(T2),
        {"type": "OVERLAY", "clips": [
            fundido(0, 1.5, 1.0, 0.0), destello(2.0, 0.5, "#3A2A1E"), destello(4.6, 0.8, "#FF00DC"),
            sub(7.5, 3.5, "Heraldo del Eco: ¿Diez? Él siempre elige a diez."),
            sub(11.5, 3.5, "Heraldo del Eco: Yo fui uno de ellos. En el Mundo Cero."),
            sub(15.5, 4.5, "Heraldo del Eco: Kenji... ¿todavía no les contaste?"),
            sub(21, 3.6, "HERALDO DEL ECO\nGuardián del Mundo Cero", y=0.45, escala=2.8),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 2, "duration": 23, "objects": {
                "saturation": K((0, 0.0), (1.5, -0.3)), "contrast": K((0, 0.0), (1.5, 0.3)),
                "temperature": K((0, 0.0), (1.5, -0.2))}},
        ]},
        eventos(T2, [
            (0.2, sonido("minecraft:entity.warden.heartbeat", 1.0, 0.8, "hostile")),
            (1.0, sonido("minecraft:entity.warden.dig", 1.0, 0.6, "hostile")),
            (2.0, sonido("minecraft:entity.wither.spawn", 0.9, 0.7, "hostile")),
            (2.1, sonido("minecraft:entity.warden.emerge", 1.0, 0.7, "hostile")),
            (4.6, sonido("minecraft:entity.ender_dragon.growl", 0.8, 0.6, "hostile")),
            (7.0, sonido("minecraft:entity.warden.heartbeat", 1.0, 0.6, "hostile")),
            (15.5, sonido("minecraft:entity.warden.roar", 1.0, 0.8, "hostile")),
            (21.0, sonido("minecraft:music.dragon", 0.8, 1.0, "music")),
            (21.1, sonido("minecraft:entity.wither.ambient", 1.0, 0.5, "hostile")),
        ]),
    ]},
}

# ---------------------------------------------------------------- 2b) Fase 2: los Espejos del Eco
T4 = 8
fase2 = {
    "meta": meta("jefe_fase2", "Los Espejos del Eco", "Mitad del combate: el jefe libera a sus mini jefes ilusionistas.", block_mob_ai=True),
    "timeline": {"tracks": [
        {"type": "CAMERA", "clips": [
            cam(0, 3.5, JEFE, (3.2, 0.3, 1.2), (2.4, 0.8, -0.6), JEFE, (55, 45), mira_parte=85.0, temblor=0.08),
            cam(3.5, 4.5, JEFE, (10, 4.5, -7), (8, 3, 7), JEFE, (68, 72), mira_parte=50.0, temblor=0.03),
        ]},
        franjas(T4),
        {"type": "OVERLAY", "clips": [
            destello(0.0, 0.6, "#FF00DC"), destello(4.4, 0.9, "#7FE8FF"),
            sub(0.6, 3.2, "Heraldo del Eco: ¿Creen que pueden confiar en lo que ven?"),
            sub(4.0, 3.6, "Heraldo del Eco: Espejos... despierten."),
            sub(5.6, 2.2, "FASE 2\nLos Espejos del Eco", y=0.42, escala=2.4),
        ]},
        {"type": "ADJUST", "clips": [
            {"start_time": 4.2, "duration": 1.6, "objects": {
                "invert": K((0, 0.0), (0.25, 0.7), (0.6, 0.0), (0.85, 0.5), (1.6, 0.0)),
                "hue": K((0, 0.0), (0.8, 0.35), (1.6, 0.0))}},
        ]},
        eventos(T4, [
            (0.1, sonido("minecraft:entity.wither.spawn", 0.8, 1.2, "hostile")),
            (1.0, sonido("minecraft:entity.illusioner.prepare_mirror", 1.0, 0.7, "hostile")),
            (4.3, sonido("minecraft:entity.illusioner.mirror_move", 1.0, 0.6, "hostile")),
            (4.4, sonido("minecraft:block.amethyst_block.resonate", 1.0, 0.5)),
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
            sub(14.5, 2.5, "Continuará...", y=0.5, escala=2.0),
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
for nombre, s in (("despertar", despertar), ("jefe_aparicion", jefe), ("jefe_fase2", fase2), ("jefe_victoria", victoria),
                  ("prueba_fase2", version_prueba(fase2, "prueba_fase2")),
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
