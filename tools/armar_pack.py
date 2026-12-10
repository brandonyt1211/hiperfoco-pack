#!/usr/bin/env python3
"""Arma manifest.json del pack Hiperfoco a partir de mods.txt, overrides/ y extra/.

Lo corre GitHub Actions cada vez que cambia algo en el repositorio. El launcher
Hiperfoco lee manifest.json al abrirse y deja cada PC igual a lo que dice:
baja los mods nuevos, cambia los actualizados y borra los que se quitaron.

Solo usa la biblioteca estandar de Python 3.

Uso local (pruebas):  python tools/armar_pack.py --repo usuario/repo --commit SHA [--api URL]
"""
import argparse
import datetime
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'brandonyt1211/hiperfoco-pack (tools/armar_pack.py)'
CARPETA_DE_TIPO = {'mod': 'mods', 'resourcepack': 'resourcepacks', 'shader': 'shaderpacks'}
CARPETAS_PERMITIDAS = ('mods/', 'resourcepacks/', 'shaderpacks/')
ID_RE = re.compile(r'^[A-Za-z0-9]{8}$')
IGNORAR = {'.gitkeep', 'LEEME.txt', 'desktop.ini', 'Thumbs.db', '.DS_Store', 'resourceful-config-web.json'}  # el último guarda un token: nunca va al repo público
MARCA_DEPS = '# --- Dependencias agregadas solas (las necesita otro mod) ---'

API = 'https://api.modrinth.com/v2'
avisos = []


class ErrorPack(Exception):
    pass


# ------------------------------------------------------------------ red
def _abrir(url, accept):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept})
    return urllib.request.urlopen(req, timeout=90)


def http_json(url, intentos=4):
    for i in range(intentos):
        try:
            with _abrir(url, 'application/json') as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (429, 500, 502, 503, 504) and i < intentos - 1:
                time.sleep(3 * (i + 1))
                continue
            raise ErrorPack(f'Modrinth respondió {e.code} a {url}')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if i < intentos - 1:
                time.sleep(3 * (i + 1))
                continue
            raise ErrorPack(f'No pude conectarme a {url}: {e}')


def http_bytes(url, intentos=3):
    for i in range(intentos):
        try:
            with _abrir(url, '*/*') as r:
                datos = r.read(300 * 1024 * 1024 + 1)
                if len(datos) > 300 * 1024 * 1024:
                    raise ErrorPack(f'{url} pesa más de 300 MB')
                return datos
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < intentos - 1:
                time.sleep(3 * (i + 1))
                continue
            raise ErrorPack(f'No pude descargar {url} (respuesta {e.code})')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if i < intentos - 1:
                time.sleep(3 * (i + 1))
                continue
            raise ErrorPack(f'No pude descargar {url}: {e}')


def q(s):
    return urllib.parse.quote(s, safe='')


def trozos(lista, n):
    for i in range(0, len(lista), n):
        yield lista[i:i + n]


# ------------------------------------------------------------------ mods.txt
class Linea:
    """Una linea de mods.txt. tipo: 'vacia', 'comentario', 'modrinth' o 'directo'."""

    def __init__(self, num, texto):
        self.num = num
        self.texto = texto
        self.tipo = 'vacia'
        self.url = ''
        self.destino = None      # ruta pedida con "->"
        self.proyecto = None     # modrinth: slug o id del proyecto
        self.version = None      # modrinth: id o numero de version (None = la ultima)
        self.auto = False        # agregada sola como dependencia
        self.lado = None         # 'cliente' = el servidor no la instala; 'servidor' = el launcher no la instala
        self.resultado = None    # dict con lo resuelto
        s = texto.strip()
        if not s:
            return
        if s.startswith('#'):
            self.tipo = 'comentario'
            return
        s = re.split(r'\s#', s, maxsplit=1)[0].strip()
        m_lado = re.search(r'\s@(cliente|servidor)$', s)
        if m_lado:
            self.lado = m_lado.group(1)
            s = re.sub(r'\s+@(cliente|servidor)$', '', s)
        if '->' in s:
            s, destino = s.split('->', 1)
            s, destino = s.strip(), destino.strip().replace('\\', '/')
            self.destino = destino
        self.url = s
        u = urllib.parse.urlsplit(s)
        if u.scheme != 'https' or not u.netloc:
            raise ErrorPack(f'mods.txt línea {num}: «{s}» no es un link https')
        host = u.netloc.lower()
        partes = [urllib.parse.unquote(p) for p in u.path.split('/') if p]
        if host in ('modrinth.com', 'www.modrinth.com'):
            if len(partes) < 2 or partes[0] not in ('mod', 'resourcepack', 'shader', 'project', 'plugin', 'datapack'):
                raise ErrorPack(f'mods.txt línea {num}: no entiendo el link de Modrinth «{s}» (pega el link del mod o de su versión)')
            self.tipo = 'modrinth'
            self.proyecto = partes[1]
            if len(partes) >= 4 and partes[2] == 'version':
                self.version = partes[3]
            return
        if host == 'cdn.modrinth.com' and len(partes) >= 5 and partes[0] == 'data' and partes[2] == 'versions':
            self.tipo = 'modrinth'
            self.proyecto = partes[1]
            self.version = partes[3]
            return
        self.tipo = 'directo'


def leer_mods(ruta):
    texto = open(ruta, encoding='utf-8-sig').read().replace('\r\n', '\n').replace('\r', '\n')
    lineas = []
    for i, t in enumerate(texto.split('\n'), 1):
        lineas.append(Linea(i, t))
    while lineas and lineas[-1].tipo == 'vacia':
        lineas.pop()
    # las dependencias agregadas antes siguen marcadas como automaticas
    auto = False
    for l in lineas:
        if l.tipo == 'comentario' and l.texto.strip() == MARCA_DEPS:
            auto = True
        elif l.tipo in ('modrinth', 'directo'):
            l.auto = auto
    return lineas


# ------------------------------------------------------------------ modrinth
def elegir_archivo(version):
    archivos = version.get('files') or []
    if not archivos:
        return None
    for f in archivos:
        if f.get('primary'):
            return f
    return archivos[0]


def es_de_fabric(version):
    return any(l in ('fabric', 'quilt') for l in version.get('loaders', []))


def ultima_version(proyecto, mc):
    """La version mas nueva de un proyecto para esta version de Minecraft (y Fabric si es un mod)."""
    p = http_json(f'{API}/project/{q(proyecto)}')
    if not p:
        raise ErrorPack(f'No existe el proyecto «{proyecto}» en Modrinth')
    params = {'game_versions': json.dumps([mc])}
    if p.get('project_type') == 'mod':
        params['loaders'] = json.dumps(['fabric'])
    lista = http_json(f'{API}/project/{q(p["id"])}/version?' + urllib.parse.urlencode(params)) or []
    if not lista:
        raise ErrorPack(f'«{p.get("title", proyecto)}» no tiene ninguna versión para Minecraft {mc}'
                        + (' con Fabric' if p.get('project_type') == 'mod' else ''))
    for v in lista:
        if v.get('version_type') == 'release':
            return v
    return lista[0]


def resolver_modrinth(lineas, mc):
    pend = [l for l in lineas if l.tipo == 'modrinth']
    ids = sorted({l.version for l in pend if l.version and ID_RE.match(l.version)})
    versiones = {}
    for t in trozos(ids, 80):
        for v in http_json(f'{API}/versions?ids=' + q(json.dumps(t))) or []:
            versiones[v['id']] = v
    errores = []
    for l in pend:
        try:
            if l.version and l.version in versiones:
                v = versiones[l.version]
            elif l.version:
                v = http_json(f'{API}/project/{q(l.proyecto)}/version/{q(l.version)}')
                if not v:
                    raise ErrorPack(f'no encontré la versión «{l.version}» de «{l.proyecto}» en Modrinth')
            else:
                v = ultima_version(l.proyecto, mc)
            l.resultado = {'version': v}
        except ErrorPack as e:
            errores.append(f'mods.txt línea {l.num}: {e}')
    if errores:  # se avisan todos juntos para no corregir de a uno
        raise ErrorPack('\n'.join(errores))
    proyectos = cargar_proyectos({l.resultado['version']['project_id'] for l in pend})
    for l in pend:
        v = l.resultado['version']
        p = proyectos.get(v['project_id'])
        if not p:
            raise ErrorPack(f'mods.txt línea {l.num}: Modrinth no devolvió el proyecto {v["project_id"]}')
        if l.proyecto not in (p['id'], p['slug']):
            # el link trae un nombre viejo del proyecto o mezcla dos proyectos: lo revisamos
            otro = http_json(f'{API}/project/{q(l.proyecto)}')
            if not otro or otro['id'] != p['id']:
                raise ErrorPack(f'mods.txt línea {l.num}: la versión {v["id"]} no es de «{l.proyecto}», es de «{p["title"]}»')
        completar_modrinth(l, v, p, mc)


def cargar_proyectos(ids):
    proyectos = {}
    for t in trozos(sorted(ids), 80):
        for p in http_json(f'{API}/projects?ids=' + q(json.dumps(t))) or []:
            proyectos[p['id']] = p
    return proyectos


def completar_modrinth(l, v, p, mc):
    tipo = p.get('project_type')
    if tipo not in CARPETA_DE_TIPO:
        raise ErrorPack(f'mods.txt línea {l.num}: «{p["title"]}» es de tipo «{tipo}» y el launcher solo instala mods, resource packs y shaders')
    if tipo == 'mod' and not es_de_fabric(v):
        raise ErrorPack(f'mods.txt línea {l.num}: «{p["title"]} {v["version_number"]}» no es para Fabric '
                        f'(es para {", ".join(v.get("loaders", [])) or "?"}). Elige la versión de Fabric.')
    if mc not in v.get('game_versions', []):
        avisos.append(f'«{p["title"]} {v["version_number"]}» no dice ser para {mc} (dice {", ".join(v.get("game_versions", [])[-4:])}).')
    f = elegir_archivo(v)
    if not f:
        raise ErrorPack(f'mods.txt línea {l.num}: «{p["title"]} {v["version_number"]}» no tiene archivos')
    destino = l.destino or f'{CARPETA_DE_TIPO[tipo]}/{f["filename"]}'
    l.resultado = {
        'version': v, 'proyecto': p,
        'archivo': {
            'path': destino, 'sha1': f['hashes']['sha1'], 'sha512': f['hashes'].get('sha512', ''),
            'size': f['size'], 'urls': [f['url']], 'nombre': f'{p["title"]} {v["version_number"]}',
        },
        'canonico': f'https://modrinth.com/{tipo}/{p["slug"]}/version/{v["id"]}',
        'comentario': f'{p["title"]} {v["version_number"]}',
    }


def ids_extra():
    ids = set()
    d = os.path.join(RAIZ, 'extra', 'mods')
    if os.path.isdir(d):
        for fn in os.listdir(d):
            if fn.lower().endswith('.jar'):
                ids.update(ids_de_jar(open(os.path.join(d, fn), 'rb').read()))
    return ids


def agregar_dependencias(lineas, mc, lock):
    """Si un mod necesita otro que no esta en la lista, lo agrega solo."""
    agregadas = []
    de_extra = ids_extra()
    try:
        omitir = set(json.load(open(os.path.join(RAIZ, 'pack.json'), encoding='utf-8')).get('dependenciasOmitidas', []))
    except Exception:
        omitir = set()
    for _ in range(6):  # dependencias de dependencias
        presentes = set()
        ids_de_mods = set(de_extra)
        for l in lineas:
            if l.tipo == 'modrinth':
                presentes.add(l.resultado['proyecto']['id'])
            elif l.tipo == 'directo':
                info = lock.get(l.url, {})
                if info.get('modrinthProyecto'):
                    presentes.add(info['modrinthProyecto'])
                ids_de_mods.update(info.get('modIds', []))
        faltan = {}
        for l in lineas:
            if l.tipo != 'modrinth' or l.resultado['proyecto'].get('project_type') != 'mod':
                continue
            for d in l.resultado['version'].get('dependencies') or []:
                if d.get('dependency_type') != 'required' or not d.get('project_id'):
                    continue
                if d['project_id'] in presentes or d['project_id'] in faltan:
                    continue
                faltan[d['project_id']] = (d.get('version_id'), l.resultado['proyecto']['title'])
        if not faltan:
            return agregadas
        proyectos = cargar_proyectos(set(faltan))
        nuevas = 0
        for pid, (vid, quien) in sorted(faltan.items()):
            p = proyectos.get(pid)
            if not p:
                avisos.append(f'{quien} necesita un proyecto que ya no existe en Modrinth ({pid}).')
                continue
            if p['slug'] in omitir or pid in omitir:
                continue  # el pack ya la trae de otra forma (pack.json: dependenciasOmitidas)
            if p['slug'] in ids_de_mods or p['slug'].replace('-', '_') in ids_de_mods:
                continue  # ya viene como archivo directo (por ejemplo desde CurseForge)
            v = http_json(f'{API}/version/{q(vid)}') if vid else None
            if not v or not es_de_fabric(v):
                v = ultima_version(pid, mc)
            l = Linea(0, f'https://modrinth.com/mod/{p["slug"]}/version/{v["id"]}')
            l.auto = True
            completar_modrinth(l, v, p, mc)
            l.resultado['comentario'] += f' (la necesita {quien})'
            lineas.append(l)
            agregadas.append(f'{p["title"]} {v["version_number"]} (la necesita {quien})')
            nuevas += 1
        if not nuevas:
            return agregadas
    return agregadas


# ------------------------------------------------------------------ archivos directos y extra
def ids_de_jar(datos):
    try:
        with zipfile.ZipFile(io.BytesIO(datos)) as z:
            meta = json.loads(z.read('fabric.mod.json').decode('utf-8'))
            ids = [meta['id']] if meta.get('id') else []
            for p in meta.get('provides', []) or []:
                ids.append(p if isinstance(p, str) else p.get('id', ''))
            return [i for i in ids if i]
    except Exception:
        return []


def resolver_directos(lineas, lock):
    usados = set()
    for l in lineas:
        if l.tipo != 'directo':
            continue
        usados.add(l.url)
        info = lock.get(l.url)
        if not info or not info.get('sha1') or not info.get('size'):
            print(f'  descargando {l.url} para calcular su huella…')
            datos = http_bytes(l.url)
            sha1 = hashlib.sha1(datos).hexdigest()
            encontrado = http_json(f'{API}/version_file/{sha1}?algorithm=sha1')
            info = {
                'archivo': urllib.parse.unquote(urllib.parse.urlsplit(l.url).path.rsplit('/', 1)[-1]),
                'sha1': sha1, 'sha512': hashlib.sha512(datos).hexdigest(), 'size': len(datos),
                'modIds': ids_de_jar(datos), 'modrinthProyecto': encontrado['project_id'] if encontrado else None,
            }
            lock[l.url] = info
        nombre = info['archivo']
        if l.destino:
            destino = l.destino
        elif nombre.lower().endswith('.jar'):
            destino = 'mods/' + nombre
        elif nombre.lower().endswith('.zip'):
            destino = 'resourcepacks/' + nombre
        else:
            raise ErrorPack(f'mods.txt línea {l.num}: no sé dónde va «{nombre}» (agrega «-> mods/{nombre}» al final de la línea)')
        urls = [l.url]
        host = urllib.parse.urlsplit(l.url).netloc.lower()
        espejos = {'edge.forgecdn.net': 'mediafilez.forgecdn.net', 'mediafilez.forgecdn.net': 'edge.forgecdn.net'}
        if host in espejos:
            urls.append(l.url.replace(host, espejos[host], 1))
        l.resultado = {
            'archivo': {'path': destino, 'sha1': info['sha1'], 'sha512': info.get('sha512', ''), 'size': info['size'],
                        'urls': urls, 'nombre': nombre},
            'comentario': nombre,
        }
    for url in list(lock):
        if url not in usados:
            del lock[url]


def archivos_extra(repo, commit):
    out = []
    base = os.path.join(RAIZ, 'extra')
    for carpeta, destino, lado in (('mods', 'mods', None), ('mods-cliente', 'mods', 'cliente'), ('mods-servidor', 'mods', 'servidor'), ('resourcepacks', 'resourcepacks', None), ('shaderpacks', 'shaderpacks', None)):
        d = os.path.join(base, carpeta)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            full = os.path.join(d, fn)
            if fn in IGNORAR or not os.path.isfile(full):
                continue
            datos = open(full, 'rb').read()
            rel = f'extra/{carpeta}/{fn}'
            e = {'path': f'{destino}/{fn}', 'sha1': hashlib.sha1(datos).hexdigest(),
                 'sha512': hashlib.sha512(datos).hexdigest(), 'size': len(datos),
                 'urls': [raw_url(repo, commit, rel)], 'nombre': fn}
            if lado:
                e['lado'] = lado
            out.append(e)
    return out


def raw_url(repo, commit, rel):
    return f'https://raw.githubusercontent.com/{repo}/{commit}/' + '/'.join(q(p) for p in rel.split('/'))


def leer_overrides(repo, commit, una_vez):
    out = []
    base = os.path.join(RAIZ, 'overrides')
    for dp, dirs, fns in os.walk(base):
        dirs.sort()
        for fn in sorted(fns):
            if fn in IGNORAR:
                continue
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, base).replace(os.sep, '/')
            if '\\' in rel or ':' in rel or rel.startswith('.') or '/.' in rel:
                raise ErrorPack(f'overrides/{rel}: ese nombre de archivo no sirve en Windows')
            if rel.startswith('launcher/') or rel.startswith('mods/'):
                raise ErrorPack(f'overrides/{rel}: esa carpeta no se puede usar en overrides (los mods van en mods.txt o extra/mods)')
            datos = open(full, 'rb').read()
            out.append({'path': rel, 'sha1': hashlib.sha1(datos).hexdigest(), 'size': len(datos),
                        'policy': 'once' if rel in una_vez else 'always',
                        'url': raw_url(repo, commit, 'overrides/' + rel)})
    vistos = {}
    for o in out:
        k = o['path'].lower()
        if k in vistos:
            raise ErrorPack(f'overrides: «{vistos[k]}» y «{o["path"]}» solo se diferencian en mayúsculas (en Windows chocan)')
        vistos[k] = o['path']
    return out


# ------------------------------------------------------------------ salida
def escribir_mods(ruta, lineas):
    out = []
    marca = False
    for l in lineas:
        if l.tipo == 'comentario' and l.texto.strip() == MARCA_DEPS:
            continue
        if l.auto and not marca:
            if out and out[-1] != '':
                out.append('')
            out.append(MARCA_DEPS)
            marca = True
        if l.tipo in ('vacia', 'comentario'):
            if marca and l.tipo == 'vacia':
                continue
            out.append(l.texto.rstrip())
            continue
        url = l.resultado.get('canonico', l.url)
        if l.destino:
            url += f' -> {l.destino}'
        if l.lado:
            url += f' @{l.lado}'
        out.append(f'{url}  # {l.resultado["comentario"]}')
    nuevo = '\n'.join(out).rstrip('\n') + '\n'
    viejo = open(ruta, encoding='utf-8', newline='').read()  # tal cual, con saltos de Windows si los tiene
    if nuevo != viejo:
        with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
            f.write(nuevo)
        return True
    return False


def leer_reglas():
    """reglas.json -> las reglas que el launcher muestra antes de JUGAR. La versión es la huella
    del texto: si cambias algo, todos tienen que volver a aceptarlas."""
    ruta = os.path.join(RAIZ, 'reglas.json')
    if not os.path.exists(ruta):
        return None
    try:
        r = json.load(open(ruta, encoding='utf-8'))
    except ValueError as e:
        raise ErrorPack(f'reglas.json no es un JSON válido: {e}')
    items = r.get('items')
    if not isinstance(items, list) or not items:
        raise ErrorPack('reglas.json: falta la lista «items»')
    for i, it in enumerate(items, 1):
        if not isinstance(it, dict) or not str(it.get('t', '')).strip() or not str(it.get('d', '')).strip():
            raise ErrorPack(f'reglas.json: la regla {i} necesita «t» (título) y «d» (texto)')
    out = {
        'titulo': str(r.get('titulo') or 'Reglas del servidor'),
        'intro': str(r.get('intro') or ''),
        'items': [{'t': str(it['t']).strip(), 'd': str(it['d']).strip()} for it in items],
        'cierre': str(r.get('cierre') or ''),
    }
    out['version'] = hashlib.sha1(json.dumps(out, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
    return out


def huella(m):
    contenido = {
        'minecraft': m['minecraft'], 'loader': m['loader'], 'server': m['server'], 'profile': m['profile'],
        'ramDefaultGB': m['ramDefaultGB'], 'launcher': m.get('launcher'), 'reglas': m.get('reglas'),
        'files': [[f['path'], f['sha1'], f['size'], f.get('lado')] for f in m['files']],
        'overrides': [[o['path'], o['sha1'], o['policy']] for o in m['overrides']],
    }
    return hashlib.sha1(json.dumps(contenido, sort_keys=True).encode()).hexdigest()


def resumen_cambios(viejo, nuevo):
    a = {f['path']: f for f in (viejo or {}).get('files', [])}
    b = {f['path']: f for f in nuevo['files']}
    nombres = lambda d, ks: sorted(d[k].get('nombre', k) for k in ks)
    agregados = nombres(b, set(b) - set(a))
    quitados = nombres(a, set(a) - set(b))
    cambiados = nombres(b, {k for k in set(a) & set(b) if a[k]['sha1'] != b[k]['sha1']})
    oa = {o['path']: o['sha1'] for o in (viejo or {}).get('overrides', [])}
    ob = {o['path']: o['sha1'] for o in nuevo['overrides']}
    configs = sorted(k for k in ob if oa.get(k) != ob[k]) + sorted(f'{k} (quitado)' for k in set(oa) - set(ob))
    return agregados, quitados, cambiados, configs


def main():
    global API
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.environ.get('GITHUB_REPOSITORY', 'brandonyt1211/hiperfoco-pack'))
    ap.add_argument('--commit', default=os.environ.get('GITHUB_SHA', ''))
    ap.add_argument('--api', default=os.environ.get('MODRINTH_API', API))
    args = ap.parse_args()
    API = args.api.rstrip('/')
    if not re.fullmatch(r'[0-9a-f]{40}', args.commit or ''):
        raise ErrorPack('Falta el commit (--commit) para armar los links')

    pack = json.load(open(os.path.join(RAIZ, 'pack.json'), encoding='utf-8'))
    mc = pack['minecraft']
    ruta_lock = os.path.join(RAIZ, 'mods.lock.json')
    lock = json.load(open(ruta_lock, encoding='utf-8')) if os.path.exists(ruta_lock) else {}
    ruta_mods = os.path.join(RAIZ, 'mods.txt')
    lineas = leer_mods(ruta_mods)
    print(f'mods.txt: {sum(1 for l in lineas if l.tipo in ("modrinth", "directo"))} entradas')

    resolver_directos(lineas, lock)
    resolver_modrinth(lineas, mc)
    agregadas = agregar_dependencias(lineas, mc, lock)

    archivos = []
    for l in lineas:
        if l.tipo in ('modrinth', 'directo'):
            a_ = l.resultado['archivo']
            if l.lado:
                a_['lado'] = l.lado
            archivos.append(a_)
    archivos += archivos_extra(args.repo, args.commit)
    vistos = {}
    for f in archivos:
        if not f['path'].startswith(CARPETAS_PERMITIDAS) or '..' in f['path'].split('/') or f['path'].count('/') != 1:
            raise ErrorPack(f'«{f["path"]}»: los archivos solo pueden ir directo en mods/, resourcepacks/ o shaderpacks/')
        if f['path'].lower() in vistos:
            raise ErrorPack(f'«{f["path"]}» está dos veces ({vistos[f["path"].lower()]} y {f["nombre"]})')
        vistos[f['path'].lower()] = f['nombre']
    proyectos = {}
    for l in lineas:
        if l.tipo == 'modrinth':
            pid = l.resultado['proyecto']['id']
            if pid in proyectos:
                raise ErrorPack(f'«{l.resultado["proyecto"]["title"]}» está dos veces en mods.txt (líneas {proyectos[pid]} y {l.num or "nueva"})')
            proyectos[pid] = l.num
    archivos.sort(key=lambda f: f['path'].lower())

    overrides = leer_overrides(args.repo, args.commit, set(pack.get('soloUnaVez', [])))
    launcher = None
    ruta_launcher = os.path.join(RAIZ, 'launcher.json')
    if os.path.exists(ruta_launcher):
        launcher = json.load(open(ruta_launcher, encoding='utf-8'))
        for k in ('version', 'url', 'sha256', 'size'):
            if not launcher.get(k):
                raise ErrorPack(f'launcher.json: falta «{k}»')

    reglas = leer_reglas()

    ahora = datetime.datetime.now(datetime.timezone.utc)
    manifest = {
        'formato': 2,
        'name': pack['name'],
        'packVersion': ahora.strftime('%Y.%m.%d') + '-' + args.commit[:7],
        'commit': args.commit,
        'generado': ahora.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'minecraft': mc,
        'loader': pack['loader'],
        'server': pack['server'],
        'ramDefaultGB': pack.get('ramDefaultGB', 8),
        'profile': pack['profile'],
        'launcher': launcher,
        'reglas': reglas,
        'files': archivos,
        'overrides': overrides,
    }
    manifest['huella'] = huella(manifest)

    ruta_manifest = os.path.join(RAIZ, 'manifest.json')
    viejo = json.load(open(ruta_manifest, encoding='utf-8')) if os.path.exists(ruta_manifest) else None
    cambio_mods = escribir_mods(ruta_mods, lineas)
    with open(ruta_lock, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dict(sorted(lock.items())), f, indent=1, ensure_ascii=False)
        f.write('\n')

    agregados, quitados, cambiados, configs = resumen_cambios(viejo, manifest)
    if viejo and viejo.get('huella') == manifest['huella']:
        print('El contenido del pack no cambió: manifest.json queda igual.')
        publicado = False
    else:
        with open(ruta_manifest, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(manifest, f, indent=1, ensure_ascii=False)
            f.write('\n')
        publicado = True

    total = sum(f['size'] for f in archivos)
    lineas_resumen = [f'## Pack {manifest["packVersion"] if publicado else (viejo or {}).get("packVersion", "")}',
                      f'{len(archivos)} archivos ({total / 1048576:.0f} MB) y {len(overrides)} configuraciones.', '']
    if not publicado:
        lineas_resumen.append('Sin cambios para los jugadores.')
    for titulo, lista in (('Mods nuevos', agregados), ('Mods quitados', quitados), ('Mods actualizados', cambiados),
                          ('Dependencias agregadas solas', agregadas), ('Configuraciones cambiadas', configs), ('Avisos', avisos)):
        if lista and (publicado or titulo == 'Avisos'):
            lineas_resumen.append(f'**{titulo}** ({len(lista)}):')
            lineas_resumen += [f'- {x}' for x in lista[:60]]
            if len(lista) > 60:
                lineas_resumen.append(f'- … y {len(lista) - 60} más')
            lineas_resumen.append('')
    texto = '\n'.join(lineas_resumen)
    print(texto)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
            f.write(texto + '\n')
    if cambio_mods:
        print('mods.txt quedó ordenado con los nombres de cada mod.')


if __name__ == '__main__':
    try:
        main()
    except ErrorPack as e:
        print(f'::error::{e}')
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
                f.write(f'## ❌ No se pudo armar el pack\n\n{e}\n\nLos jugadores siguen con la versión anterior, no se rompió nada.\n')
        sys.exit(1)
