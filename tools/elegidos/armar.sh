#!/bin/sh
# Genera los recursos del mod (texturas, modelo del titán, cinemáticas).
# El .jar lo compila la Action «Compilar mods» (tools/elegidos con Gradle) y lo deja en extra/mods/.
set -e
cd "$(dirname "$0")"
FMT="${1:-}"
python3 texturas.py recursos/resourcepacks/prioridad > /dev/null
python3 modelo_titan.py recursos/resourcepacks/prioridad > /dev/null
python3 modelos_vanilla.py recursos/resourcepacks/prioridad
python3 modelos_jefes.py recursos/resourcepacks/prioridad
python3 gen_cinematicas.py recursos/elegidos_cinematicas $FMT
echo "recursos listos"
