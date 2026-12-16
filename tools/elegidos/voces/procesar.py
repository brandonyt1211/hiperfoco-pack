"""Corta cada toma de ElevenLabs en sus líneas y las pasa a .ogg para Minecraft.

Los cortes salen de una transcripción con marcas de tiempo por palabra (faster-whisper): cada línea va
desde su primera palabra hasta la última, así no importa cuánto duren las pausas.
Uso: python procesar.py <carpeta con narrador.mp3, kenji.mp3, heraldo.mp3> <carpeta sounds/voz> <sounds.json>
"""
import difflib, json, os, re, subprocess, sys, unicodedata

ent, sal, sj = sys.argv[1:4]
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(sal, exist_ok=True)
lineas = json.load(open(os.path.join(AQUI, 'lineas.json'), encoding='utf-8'))
fase2 = set(lineas.pop("_fase2_heraldo"))

# Ritmo: las tomas salen muy pausadas; se aceleran a ~1,28x sin cambiar el tono (atempo). El narrador además
# sube un poco el tono para que no suene grave. El Heraldo lleva sala; en la fase 2, más cuerpo y eco.
# Líneas con trato propio: el «¡Volveré!» final va casi a velocidad natural para que respire el drama.
ESPECIAL = {
    "h18": ("asetrate=44100*0.86,aresample=44100,atempo=1.2,highpass=f=35,bass=g=5:f=85,"
            "aecho=0.9:0.6:70|160|300:0.25|0.15|0.08,loudnorm=I=-13:TP=-1"),
}
efecto = {
    "narrador": "asetrate=44100*1.06,aresample=44100,atempo=1.2,highpass=f=60,loudnorm=I=-14:TP=-1",       # 1,28x
    "kenji": "atempo=1.28,highpass=f=60,loudnorm=I=-14:TP=-1",
    "heraldo": "atempo=1.28,highpass=f=45,aecho=0.9:0.5:35|70:0.12|0.07,loudnorm=I=-13:TP=-1",
    # Fase 2: un tono más grave (x0,84) y más cuerpo; el ritmo queda en ~1,2x.
    "heraldo_f2": ("asetrate=44100*0.84,aresample=44100,atempo=1.43,highpass=f=35,bass=g=5:f=85,"
                   "aecho=0.9:0.55:60|130|240:0.2|0.12|0.06,loudnorm=I=-13:TP=-1"),
}

def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9ñ]', '', w)

import numpy as np
from faster_whisper import WhisperModel
modelo = WhisperModel("small", device="cpu", compute_type="int8")

duraciones, sonidos = {}, {}
for archivo, items in lineas.items():
    quien = archivo.rstrip('0123456789')
    f = os.path.join(ent, archivo + '.mp3')
    crudo = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                           capture_output=True, check=True).stdout
    segs, _ = modelo.transcribe(np.frombuffer(crudo, dtype=np.float32), language="es", word_timestamps=True, vad_filter=False)
    pal = [(norm(w.word), w.start, w.end) for s in segs for w in s.words if norm(w.word)]
    esperadas, dueño = [], []
    for k, (vid, texto) in enumerate(items):
        for w in texto.split():
            if norm(w):
                esperadas.append(norm(w)); dueño.append(k)
    sm = difflib.SequenceMatcher(None, esperadas, [p[0] for p in pal], autojunk=False)
    rango = {}
    for a, b, n in sm.get_matching_blocks():
        for j in range(n):
            k = dueño[a + j]; t0, t1 = pal[b + j][1], pal[b + j][2]
            r = rango.setdefault(k, [t0, t1]); r[0] = min(r[0], t0); r[1] = max(r[1], t1)
    faltan = [items[k][0] for k in range(len(items)) if k not in rango]
    print(quien, 'palabras', len(pal), 'esperadas', len(esperadas), 'coinciden', sum(n for *_, n in sm.get_matching_blocks()))
    if faltan:
        sys.exit(f'{quien}: no encontré en el audio las líneas {faltan}')
    for k, (vid, texto) in enumerate(items):
        a, b = rango[k]
        # margen: hasta la mitad del silencio con la línea vecina, como mucho 0,25 s
        prev_fin = rango[k - 1][1] if k > 0 else 0.0
        sig_ini = rango[k + 1][0] if k + 1 < len(items) else b + 0.6
        a = max(prev_fin + (a - prev_fin) / 2, a - 0.25, 0.0)
        b = min(b + (sig_ini - b) / 2, b + 0.35)
        out = os.path.join(sal, vid + '.ogg')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', f,
                        '-af', ESPECIAL.get(vid, efecto['heraldo_f2' if vid in fase2 else quien]) + ',afade=t=in:d=0.03',
                        '-ac', '1', '-ar', '44100', '-c:a', 'libvorbis', '-q:a', '7', out], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                                 capture_output=True, text=True).stdout)
        duraciones[vid] = round(d, 2)
        sonidos['voz.' + vid] = {"category": "voice", "subtitle": "elegidos.voz." + quien,
                                 "sounds": [{"name": "elegidos:voz/" + vid, "stream": True}]}
        print(f'  {vid} {a:6.2f}-{b:6.2f}  {d:4.2f}s  {texto}')
json.dump(sonidos, open(sj, 'w'), indent=1)
json.dump(duraciones, open(os.path.join(AQUI, 'duraciones.json'), 'w'), indent=1)
print('listo', len(duraciones), 'voces')
