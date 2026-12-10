#!/usr/bin/env python3
"""Verifica que el pack nuevo sea compatible ANTES de publicarlo.

1) Revisión de dependencias (como lo hace Fabric al arrancar): mods que faltan, versiones que no
   corresponden, mods que se declaran incompatibles entre sí, ids repetidos.
2) Arranque de prueba de un servidor Fabric real con los mods del servidor: si se cae
   (por ejemplo dos mods que modifican lo mismo), el pack NO se publica.

Si algo falla sale con código 1: la Action se queda en rojo y manifest.json no se actualiza.
"""
import argparse
import concurrent.futures
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'hiperfoco-pack-verificador'}


# ------------------------------------------------------------------ versiones (reglas de Fabric)
def parse_ver(s):
    s = str(s).strip()
    sin_build = s.split('+')[0]
    pre = sin_build.split('-', 1)[1].split('.') if '-' in sin_build else None
    nucleo = sin_build.split('-')[0]
    partes = []
    for p in nucleo.split('.'):
        if p in ('x', 'X', '*'):
            partes.append(None)
        elif p.isdigit():
            partes.append(int(p))
        else:
            return None  # versión rara (p. ej. "mc1.20"): no se puede juzgar
    return partes, pre


def _id(x):
    return (0, int(x), '') if x.isdigit() else (1, 0, x)


def cmp(a, b):
    pa = [0 if p is None else p for p in a[0]]
    pb = [0 if p is None else p for p in b[0]]
    n = max(len(pa), len(pb))
    pa += [0] * (n - len(pa))
    pb += [0] * (n - len(pb))
    if pa != pb:
        return -1 if pa < pb else 1
    ra, rb = a[1], b[1]   # sin prerelease es MAYOR que con prerelease
    if ra is None and rb is None:
        return 0
    if ra is None:
        return 1
    if rb is None:
        return -1
    ka, kb = [_id(x) for x in ra], [_id(x) for x in rb]
    return (ka > kb) - (ka < kb)


def coincide_comp(ver, comp):
    """True/False, o None si no se puede juzgar."""
    comp = comp.strip()
    if comp in ('*', '', 'x', 'X'):
        return True
    v = parse_ver(ver)
    if v is None:
        return None
    m = re.match(r'^(>=|<=|>|<|=|\^|~)?\s*(.+)$', comp)
    op, rhs = m.group(1) or '=', m.group(2)
    r = parse_ver(rhs)
    if r is None:
        return None
    if None in r[0]:  # 1.20.x
        pref = [p for p in r[0] if p is not None]
        base = v[0][:len(pref)] + [0] * max(0, len(pref) - len(v[0]))
        if op in ('=',):
            return base == pref
        r = (pref + [0] * (len(r[0]) - len(pref)), r[1])
        op = '>=' if op == '^' else op
    c = cmp(v, r)
    if op == '=':
        return c == 0
    if op == '>=':
        return c >= 0
    if op == '>':
        return c > 0
    if op == '<=':
        return c <= 0
    if op == '<':
        return c < 0
    if op == '^':
        sup = [r[0][0] + 1] + [0] * (len(r[0]) - 1)
        return c >= 0 and cmp(v, (sup, None)) < 0
    if op == '~':
        sup = r[0][:1] + [(r[0][1] if len(r[0]) > 1 else 0) + 1] + [0] * max(0, len(r[0]) - 2)
        return c >= 0 and cmp(v, (sup, None)) < 0
    return None


def coincide(ver, rango):
    """rango: texto o lista (lista = o). Devuelve True/False/None."""
    opciones = rango if isinstance(rango, list) else [rango]
    visto_none = False
    for o in opciones:
        res = [coincide_comp(ver, c) for c in str(o).split()] or [True]
        if any(x is False for x in res):
            continue
        if any(x is None for x in res):
            visto_none = True
            continue
        return True
    return None if visto_none else False


# ------------------------------------------------------------------ jars
def leer_mod_json(z, nombre='fabric.mod.json'):
    try:
        return json.loads(z.read(nombre).decode('utf-8-sig'), strict=False)
    except Exception:
        return None


def mods_de_jar(datos, origen, profundidad=0):
    """[(info, origen)] del jar y de los que lleva dentro (jar-in-jar)."""
    out = []
    try:
        z = zipfile.ZipFile(io.BytesIO(datos))
    except Exception:
        return out
    info = leer_mod_json(z)
    if info:
        out.append((info, origen))
        if profundidad < 3:
            for j in info.get('jars', []) or []:
                f = j.get('file') if isinstance(j, dict) else None
                if f:
                    try:
                        out += mods_de_jar(z.read(f), origen + ' > ' + os.path.basename(f), profundidad + 1)
                    except KeyError:
                        pass
    return out


def descargar(f, cache, local):
    nombre = f['sha1'] + '.jar'
    dst = os.path.join(cache, nombre)
    if os.path.exists(dst) and hashlib.sha1(open(dst, 'rb').read()).hexdigest() == f['sha1']:
        return open(dst, 'rb').read()
    if local:
        p = os.path.join(local, os.path.basename(f['path']))
        if os.path.exists(p):
            return open(p, 'rb').read()
    ultimo = None
    for u in f['urls']:
        for _ in range(3):
            try:
                req = urllib.request.Request(u, headers=UA)
                with urllib.request.urlopen(req, timeout=120) as r:
                    d = r.read()
                if hashlib.sha1(d).hexdigest() != f['sha1']:
                    raise ValueError('sha1 distinto')
                os.makedirs(cache, exist_ok=True)
                open(dst, 'wb').write(d)
                return d
            except Exception as e:  # noqa
                ultimo = e
                time.sleep(2)
    raise RuntimeError(f'no pude bajar {f["path"]}: {ultimo}')


# ------------------------------------------------------------------ 1) dependencias
def nombre_de(info):
    return info.get('name') or info.get('id')


def revisar_dependencias(archivos, datos, mc, loader, etiqueta):
    """archivos: lista de entradas del manifest que forman este conjunto."""
    errores, avisos = [], []
    mods = []  # (info, origen, nivelRaiz)
    for f in archivos:
        encontrados = mods_de_jar(datos[f['path']], os.path.basename(f['path']))
        for i, (info, origen) in enumerate(encontrados):
            mods.append((info, origen, i == 0))
    proveido = {'minecraft': mc, 'fabricloader': loader, 'java': '17'}
    quien = {}
    for info, origen, raiz in mods:
        ids = [info.get('id')]
        for p in info.get('provides', []) or []:
            ids.append(p if isinstance(p, str) else p.get('id'))
        for i in ids:
            if not i:
                continue
            if i in quien and raiz and quien[i][1]:
                errores.append(f'[{etiqueta}] el mod «{i}» viene en dos archivos: {quien[i][0]} y {origen}')
            if i not in quien or (raiz and not quien[i][1]):
                quien[i] = (origen, raiz)
            v_ = info.get('version', '*')
            if not isinstance(v_, str):
                v_ = '*'
            if i not in proveido:
                proveido[i] = v_
            else:  # si varios lo traen, vale la versión más nueva
                a_, b_ = parse_ver(v_), parse_ver(proveido[i])
                if a_ and b_ and cmp(a_, b_) > 0:
                    proveido[i] = v_
    for info, origen, raiz in mods:
        n = f'{nombre_de(info)} ({origen})'
        for dep, rango in (info.get('depends') or {}).items():
            if dep == 'java':
                continue
            if dep not in proveido:
                errores.append(f'[{etiqueta}] {n} necesita «{dep}» y no está en el pack')
            else:
                ok = coincide(proveido[dep], rango)
                if ok is False:
                    errores.append(f'[{etiqueta}] {n} necesita {dep} {rango} pero el pack trae {proveido[dep]}')
        for dep, rango in (info.get('breaks') or {}).items():
            if dep in proveido and coincide(proveido[dep], rango) is True:
                errores.append(f'[{etiqueta}] {n} es incompatible con {dep} {proveido[dep]} (declarado por el mod)')
        for dep, rango in (info.get('conflicts') or {}).items():
            if dep in proveido and coincide(proveido[dep], rango) is True:
                avisos.append(f'[{etiqueta}] {n} dice que puede fallar con {dep} {proveido[dep]}')
    return errores, avisos


# ------------------------------------------------------------------ 2) arranque de prueba
def http_json(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def pistas_de_fallo(texto):
    pistas = []
    for m in re.finditer(r'Mixin \[([^\]]+)\] from phase .* in config \[[^\]]+\] FAILED during \w+', texto):
        pistas.append('Mixin que falló: ' + m.group(0)[:300])
    for m in re.finditer(r'merged by ([\w\.\$/-]+)', texto):
        pistas.append('ya modificado por: ' + m.group(1))
    for m in re.finditer(r"Could not execute entrypoint stage '[^']+' due to errors, provided by '([^']+)'", texto):
        pistas.append('entrada que falló, del mod: ' + m.group(1))
    for m in re.finditer(r'Incompatible mod set!?[\s\S]{0,900}', texto):
        pistas.append(m.group(0)[:900])
    for m in re.finditer(r'Caused by: [^\n]{0,300}', texto):
        pistas.append(m.group(0))
    vistas, out = set(), []
    for p in pistas:
        if p not in vistas:
            vistas.add(p)
            out.append(p)
    return out[:14]


def arranque_de_prueba(archivos, datos, mc, loader, ram, tiempo_max):
    base = os.path.join(RAIZ, '.prueba-servidor')
    shutil.rmtree(base, ignore_errors=True)
    os.makedirs(os.path.join(base, 'mods'))
    for f in archivos:
        open(os.path.join(base, 'mods', os.path.basename(f['path'])), 'wb').write(datos[f['path']])
    cfg = os.path.join(RAIZ, 'overrides', 'config')
    if os.path.isdir(cfg):
        shutil.copytree(cfg, os.path.join(base, 'config'))
    open(os.path.join(base, 'eula.txt'), 'w').write('eula=true\n')
    open(os.path.join(base, 'server.properties'), 'w').write(
        'online-mode=false\nview-distance=2\nsimulation-distance=2\nmax-tick-time=-1\nspawn-protection=0\nlevel-name=prueba\n')
    inst = http_json('https://meta.fabricmc.net/v2/versions/installer')[0]['version']
    url = f'https://meta.fabricmc.net/v2/versions/loader/{mc}/{loader}/{inst}/server/jar'
    print(f'Bajando el arranque de Fabric {loader} para Minecraft {mc}...', flush=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        open(os.path.join(base, 'fabric-server-launch.jar'), 'wb').write(r.read())
    cmd = ['java', f'-Xmx{ram}G', '-Xms1G', '-jar', 'fabric-server-launch.jar', 'nogui']
    print('Arrancando el servidor de prueba con', len(archivos), 'mods...', flush=True)
    p = subprocess.Popen(cmd, cwd=base, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
    lineas, listo = [], threading.Event()

    def leer():
        for l in p.stdout:
            lineas.append(l)
            if re.search(r'\]: Done \(', l):
                listo.set()
    t = threading.Thread(target=leer, daemon=True)
    t.start()
    t0 = time.time()
    while time.time() - t0 < tiempo_max and p.poll() is None and not listo.is_set():
        time.sleep(1)
    ok = listo.is_set()
    if ok:
        try:
            p.stdin.write('stop\n')
            p.stdin.flush()
            p.wait(timeout=90)
        except Exception:
            p.kill()
    else:
        if p.poll() is None:
            p.kill()
    t.join(5)
    texto = ''.join(lineas)
    open(os.path.join(RAIZ, 'arranque-prueba.log'), 'w', encoding='utf-8').write(texto)
    shutil.rmtree(os.path.join(base, 'prueba'), ignore_errors=True)
    if ok:
        return True, '', texto
    motivo = 'se pasó del tiempo sin terminar de arrancar' if p.returncode is None or time.time() - t0 >= tiempo_max else f'el servidor se cerró (código {p.returncode}) antes de arrancar'
    return False, motivo, texto


# ------------------------------------------------------------------ principal
def resumen(texto):
    ruta = os.environ.get('GITHUB_STEP_SUMMARY')
    if ruta:
        with open(ruta, 'a', encoding='utf-8') as f:
            f.write(texto + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--manifest', default=os.path.join(RAIZ, 'manifest.json'))
    ap.add_argument('--cache', default=os.path.join(RAIZ, '.cache-jars'))
    ap.add_argument('--local-jars', default=None, help='solo pruebas: carpeta con los jars')
    ap.add_argument('--sin-arranque', action='store_true')
    ap.add_argument('--siempre', action='store_true', help='verificar aunque los mods no hayan cambiado')
    ap.add_argument('--ram', type=int, default=7)
    ap.add_argument('--tiempo-max', type=int, default=900)
    a = ap.parse_args()

    m = json.load(open(a.manifest, encoding='utf-8'))
    mc, loader = m['minecraft'], m['loader']['version']
    mods = [f for f in m['files'] if f['path'].startswith('mods/')]

    # ¿cambió algún mod desde el pack publicado?
    if not a.siempre:
        try:
            viejo = json.loads(subprocess.check_output(['git', 'show', 'HEAD:manifest.json'], cwd=RAIZ, stderr=subprocess.DEVNULL))
            f = lambda d: {(x['path'], x['sha1'], x.get('lado')) for x in d['files']}
            if f(viejo) == f(m):
                print('Los mods no cambiaron: no hace falta verificar.')
                resumen('### Verificación\nLos mods no cambiaron desde el pack publicado.')
                return 0
        except Exception:
            pass

    print(f'Bajando {len(mods)} mods para revisarlos...', flush=True)
    datos = {}
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(descargar, f, a.cache, a.local_jars): f for f in mods}
        for fu in concurrent.futures.as_completed(futs):
            datos[futs[fu]['path']] = fu.result()

    errores, avisos = [], []
    srv = [f for f in mods if f.get('lado') != 'cliente']
    e, w = revisar_dependencias(srv, datos, mc, loader, 'servidor')
    errores += e
    avisos += w
    cli = [f for f in mods if f.get('lado') != 'servidor']
    e, w = revisar_dependencias(cli, datos, mc, loader, 'jugadores')
    errores += e
    avisos += w

    # limpiar la caché de jars que ya no se usan
    if os.path.isdir(a.cache):
        usados = {f['sha1'] + '.jar' for f in mods}
        for n in os.listdir(a.cache):
            if n not in usados:
                os.remove(os.path.join(a.cache, n))

    md = ['### Verificación de compatibilidad']
    if avisos:
        md += ['**Avisos** (no detienen el pack):'] + [f'- {x}' for x in avisos]
    if errores:
        md += ['**No se publica el pack. Problemas encontrados:**'] + [f'- {x}' for x in errores]
        resumen('\n'.join(md))
        print('\n'.join(errores), file=sys.stderr)
        return 1
    print('Dependencias: todo en orden.')
    md.append('Dependencias: todo en orden.')

    forzar = '[forzar]' in os.environ.get('MENSAJE_COMMIT', '')
    if a.sin_arranque or forzar:
        md.append('Arranque de prueba: omitido.')
        resumen('\n'.join(md))
        return 0
    ok, motivo, log = arranque_de_prueba(srv, datos, mc, loader, a.ram, a.tiempo_max)
    if ok:
        md.append(f'Arranque de prueba del servidor con {len(srv)} mods: **correcto**.')
        resumen('\n'.join(md))
        print('Arranque de prueba correcto.')
        return 0
    md.append(f'**El servidor de prueba no arrancó: {motivo}. No se publica el pack.**')
    md += ['', 'Pistas:'] + ['- `' + p.replace('`', "'")[:400] + '`' for p in pistas_de_fallo(log)]
    md += ['', '<details><summary>Final del registro</summary>', '', '```', ''.join(log.splitlines(True)[-60:]), '```', '</details>']
    resumen('\n'.join(md))
    print(f'El servidor de prueba no arrancó: {motivo}', file=sys.stderr)
    print('\n'.join(pistas_de_fallo(log)), file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
