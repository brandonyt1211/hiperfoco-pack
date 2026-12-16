"""Corta cada toma de ElevenLabs en líneas (separadas por silencios largos) y las pasa a .ogg para Minecraft.
Uso: python procesar.py <carpeta con narrador.mp3, kenji.mp3, heraldo.mp3> <carpeta sounds/voz> <sounds.json>
El Heraldo lleva efecto: voz más grave, eco y un poco de distorsión digital.
"""
import json, os, re, subprocess, sys

ent, sal, sj = sys.argv[1:4]
os.makedirs(sal, exist_ok=True)
lineas = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lineas.json')))
efecto = {
    "narrador": "highpass=f=70,loudnorm=I=-16:TP=-1.5",
    "kenji": "highpass=f=80,loudnorm=I=-16:TP=-1.5",
    "heraldo": ("asetrate=44100*0.82,aresample=44100,atempo=1.12,"
                "aecho=0.8:0.6:60|140:0.35|0.2,acrusher=bits=10:mix=0.18,"
                "lowpass=f=6500,loudnorm=I=-15:TP=-1.5"),
}
duraciones, sonidos = {}, {}
for quien, ids in lineas.items():
    f = os.path.join(ent, quien + '.mp3')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-38dB:d=1.2', '-f', 'null', '-'],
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
    print(quien, 'segmentos', len(cortes), 'esperados', len(ids), [round(b - a, 2) for a, b in cortes])
    if len(cortes) != len(ids):
        sys.exit(f'{quien}: el número de cortes no coincide')
    for i, (a, b) in zip(ids, cortes):
        a, b = max(0, a - 0.08), b + 0.15
        out = os.path.join(sal, i + '.ogg')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', f,
                        '-af', efecto[quien] + ',afade=t=in:d=0.05', '-ac', '1', '-ar', '44100', '-c:a', 'libvorbis', '-q:a', '5', out], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                                 capture_output=True, text=True).stdout)
        duraciones[i] = round(d, 2)
        sonidos['voz.' + i] = {"category": "voice", "subtitle": "elegidos.voz." + quien,
                               "sounds": [{"name": "elegidos:voz/" + i, "stream": True}]}
json.dump(sonidos, open(sj, 'w'), indent=1)
json.dump(duraciones, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'duraciones.json'), 'w'), indent=1)
print('listo', len(duraciones), 'voces')
