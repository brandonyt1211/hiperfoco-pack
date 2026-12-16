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
efecto = {
    "narrador": "highpass=f=50,loudnorm=I=-16:TP=-1.5",
    "kenji": "highpass=f=60,loudnorm=I=-16:TP=-1.5",
    "heraldo": "highpass=f=45,aecho=0.9:0.5:35|70:0.12|0.07,loudnorm=I=-15:TP=-1.5",
    "heraldo_f2": ("asetrate=44100*0.93,aresample=44100,atempo=1.075,bass=g=3:f=90,"
                   "aecho=0.9:0.55:60|130|240:0.2|0.12|0.06,loudnorm=I=-15:TP=-1.5"),
}
duraciones, sonidos = {}, {}
for archivo, ids in lineas.items():
    quien = archivo.rstrip('0123456789')
    f = os.path.join(ent, archivo + '.mp3')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-42dB:d=1.0', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    total = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', r).groups()[2]) + 60 * int(re.search(r'Duration: (\d+):(\d+)', r).group(2))
    cortes, t = [], 0.0
    for a, b in zip(ini, fin):
        if a > t + 0.2:
            cortes.append((t, a))
        t = b
    if total > t + 0.2:
        cortes.append((t, total))
    # Si una línea tiene una pausa larga por dentro, quedan cortes de más: se unen los más cercanos.
    while len(cortes) > len(ids):
        j = min(range(len(cortes) - 1), key=lambda k: cortes[k + 1][0] - cortes[k][1])
        cortes[j:j + 2] = [(cortes[j][0], cortes[j + 1][1])]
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
