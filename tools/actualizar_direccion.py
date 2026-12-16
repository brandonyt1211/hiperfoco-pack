#!/usr/bin/env python3
"""Mantiene al día la dirección del servidor.

DatHost le cambia el dominio y el puerto al servidor cada vez que se reinicia. Este script
pregunta a la API de DatHost cuál es la dirección actual y, si cambió, la corrige en:
  - pack.json                      (la que lee el launcher)
  - el menú principal del juego    (botón JUGAR y contador de jugadores)
  - overrides/servers.dat          (lista de servidores de los jugadores nuevos)
Lo corre GitHub Actions cada pocos minutos (.github/workflows/direccion-servidor.yml).
Escribe "CAMBIO=1" en $GITHUB_OUTPUT si modificó algo.
"""
import base64
import json
import os
import re
import struct
import sys
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVIDOR_ID = os.environ.get('DATHOST_SERVER_ID', '6b11b391d697f9328b9ada31')
MENU = 'overrides/config/fancymenu/customization/hiperfoco_titulo.txt'
DIR_RE = re.compile(r'^[a-z0-9-]+\.dathost\.net:\d{2,5}$')


def leer_servidor():
    falso = os.environ.get('DATHOST_FAKE_JSON')  # solo pruebas
    if falso:
        return json.loads(falso)
    mail, clave = os.environ.get('DATHOST_EMAIL'), os.environ.get('DATHOST_PASSWORD')
    if not mail or not clave:
        print('Faltan los secretos DATHOST_EMAIL y DATHOST_PASSWORD en GitHub (Settings > Secrets and variables > Actions).')
        sys.exit(0)
    req = urllib.request.Request(f'https://dathost.com/api/0.1/game-servers/{SERVIDOR_ID}')
    req.add_header('Authorization', 'Basic ' + base64.b64encode(f'{mail}:{clave}'.encode()).decode())
    req.add_header('Accept', 'application/json')
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def salida(cambio):
    ruta = os.environ.get('GITHUB_OUTPUT')
    if ruta:
        with open(ruta, 'a') as f:
            f.write(f'CAMBIO={1 if cambio else 0}\n')


def main():
    info = leer_servidor()
    host, puerto = info.get('ip'), (info.get('ports') or {}).get('game')
    if not host or not puerto:
        print('La API no devolvió dominio y puerto; no toco nada.')
        return salida(False)
    nueva = f'{host}:{puerto}'
    if not DIR_RE.match(nueva):
        print(f'Dirección rara ({nueva}); no toco nada.')
        return salida(False)
    if not info.get('on'):
        print('El servidor está apagado; espero a que arranque para mirar su dirección.')
        return salida(False)

    pack = os.path.join(RAIZ, 'pack.json')
    actual = json.load(open(pack, encoding='utf-8'))['server']['address']
    if actual == nueva:
        print(f'Sin cambios: {actual}')
        return salida(False)
    print(f'Dirección nueva: {actual} -> {nueva}')

    for rel in ['pack.json', MENU]:
        ruta = os.path.join(RAIZ, rel)
        s = open(ruta, encoding='utf-8').read()
        if actual not in s:
            print(f'AVISO: {rel} no tenía la dirección {actual}')
        open(ruta, 'w', encoding='utf-8').write(s.replace(actual, nueva))

    ruta = os.path.join(RAIZ, 'overrides/servers.dat')
    b = open(ruta, 'rb').read()
    ob, nb = actual.encode(), nueva.encode()
    i = b.find(ob)
    if i >= 2 and struct.unpack('>H', b[i - 2:i])[0] == len(ob):
        b = b[:i - 2] + struct.pack('>H', len(nb)) + nb + b[i + len(ob):]
        open(ruta, 'wb').write(b)
    else:
        print('AVISO: servers.dat no tenía la dirección anterior')
    salida(True)


if __name__ == '__main__':
    main()
