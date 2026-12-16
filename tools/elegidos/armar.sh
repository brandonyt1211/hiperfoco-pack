#!/bin/sh
# Arma extra/mods/elegidos-del-caos.jar (necesita Java 17+ y Python 3 con Pillow)
set -e
cd "$(dirname "$0")"
FMT="${1:-}"
python3 texturas.py recursos > /dev/null
python3 modelo_titan.py recursos > /dev/null
python3 gen_cinematicas.py recursos/elegidos_cinematicas $FMT
rm -rf .build && mkdir -p .build/stubs .build/clases
javac --release 17 -d .build/stubs stubs/net/fabricmc/api/ModInitializer.java stubs/net/fabricmc/loader/api/FabricLoader.java
javac --release 17 -encoding UTF-8 -cp .build/stubs -d .build/clases java/hiperfoco/elegidos/Instalador.java
cp -r recursos/. .build/clases/
rm -f ../../extra/mods/elegidos-del-caos.jar
(cd .build/clases && jar --create --file ../../../../extra/mods/elegidos-del-caos.jar .)
rm -rf .build
echo "listo: extra/mods/elegidos-del-caos.jar"
