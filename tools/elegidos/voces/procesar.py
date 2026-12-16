"""Corta cada toma de ElevenLabs en líneas (separadas por silencios largos) y las pasa a .ogg para Minecraft.
Uso: python procesar.py <carpeta con narrador.mp3, kenji.mp3, heraldo.mp3> <carpeta sounds/voz> <sounds.json>
El Heraldo lleva efecto: voz más grave, eco y un poco de distorsión digital.
"""
import json, os, re, subprocess, sys

ent, sal, sj = sys.argv[1:4]
os.makedirs(sal, exist_ok=True)
lineas = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lineas.json')))
fase2 = set(lineas.pop("_fase2_heraldo"))
# Procesado mínimo para que suenen naturales: solo nivel parejo. El Heraldo lleva un poco de sala;
# en la fase 2, apenas más grave y con eco de caverna suave.
# Ritmo: las tomas salen pausadas, así que se aceleran sin cambiar el tono (atempo). El narrador además
# sube un poco el tono para que no suene grave.
efecto = {
    "narrador": "asetrate=44100*1.06,aresample=44100,atempo=1.13,highpass=f=60,loudnorm=I=-16:TP=-1.5",
    "kenji": "atempo=1.15,highpass=f=60,loudnorm=I=-16:TP=-1.5",
    "heraldo": "atempo=1.18,highpass=f=45,aecho=0.9:0.5:35|70:0.12|0.07,loudnorm=I=-15:TP=-1.5",
    "heraldo_f2": "atempo=1.12,highpass=f=40,bass=g=3:f=90,aecho=0.9:0.55:60|130|240:0.18|0.1|0.05,loudnorm=I=-15:TP=-1.5",
}
duraciones, sonidos = {}, {}
for archivo, ids in lineas.items():
    quien = archivo.rstrip('0123456789')
    f = os.path.join(ent, archivo + '.mp3')
    # Se buscan todos los silencios (desde medio segundo) y se corta en los N-1 más largos: así cada
    # línea queda entera aunque tenga pausas propias, y no depende de un largo fijo de separación.
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-42dB:d=0.45', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    dur = re.search(r'Duration: (\d+):(\d+):([\d.]+)', dur_txt := r).groups()
    total = int(dur[0]) * 3600 + int(dur[1]) * 60 + float(dur[2])
    sil = [(a_, b_) for a_, b_ in zip(ini, fin) if a_ > 0.05 and b_ < total - 0.05]
    cortar = sorted(sorted(sil, key=lambda x: x[0] - x[1])[:len(ids) - 1])
    if len(cortar) < len(ids) - 1:
        sys.exit(f'{quien}: hay menos pausas que líneas')
    cortes, t = [], (fin[0] if ini and ini[0] <= 0.05 else 0.0)
    for a_, b_ in cortar:
        cortes.append((t, a_)); t = b_
    fin_audio = ini[-1] if ini and ini[-1] > t and (not fin or fin[-1] >= total - 0.06 or len(fin) < len(ini)) else total
    cortes.append((t, fin_audio))
    print(quien, 'segmentos', len(cortes), 'esperados', len(ids), [round(b - a, 2) for a, b in cortes])
    if len(cortes) != len(ids):
        sys.exit(f'{quien}: el número de cortes no coincide')
    for i, (a, b) in zip(ids, cortes):
        if i == '_':
            continue
        a, b = max(0, a - 0.08), b + 0.15
        out = os.path.join(sal, i + '.ogg')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', f,
                        '-af', efecto['heraldo_f2' if i in fase2 else quien] + ',afade=t=in:d=0.05', '-ac', '1', '-ar', '44100', '-c:a', 'libvorbis', '-q:a', '7', out], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                                 capture_output=True, text=True).stdout)
        duraciones[i] = round(d, 2)
        sonidos['voz.' + i] = {"category": "voice", "subtitle": "elegidos.voz." + quien,
                               "sounds": [{"name": "elegidos:voz/" + i, "stream": True}]}
json.dump(sonidos, open(sj, 'w'), indent=1)
json.dump(duraciones, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'duraciones.json'), 'w'), indent=1)
print('listo', len(duraciones), 'voces')
