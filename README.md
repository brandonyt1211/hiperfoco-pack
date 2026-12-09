# Hiperfoco – pack del servidor

Este repositorio es la **fuente de verdad** del pack de Hiperfoco. El launcher (`Hiperfoco.exe`) lo lee cada vez que se abre y deja la instalación de cada jugador igual a lo que hay aquí.

## Cómo agregar, quitar o actualizar un mod

Todo se hace editando **`mods.txt`** (botón del lápiz en GitHub → *Commit changes*).

- **Agregar**: pega el link del mod de Modrinth en una línea nueva. Con `https://modrinth.com/mod/<mod>` toma la última versión para 1.20.1 + Fabric. Las librerías que necesite se agregan solas.
- **Quitar**: borra la línea.
- **Actualizar**: cambia el link por el de la versión nueva.
- **Comentarios**: las líneas con `#` se ignoran.
- **Cambiar la ruta** (por ejemplo un resource pack): `link -> resourcepacks/nombre.zip`.

Al guardar, una GitHub Action (pestaña *Actions*) regenera `manifest.json` en 1–2 minutos. Si algo está mal (mod de Forge, duplicado, link inválido) la Action falla en rojo y **el pack anterior se mantiene**, así nadie recibe un pack roto.

## Mods que no están en Modrinth

- Link directo a un `.jar` (por ejemplo CurseForge): ponlo en `mods.txt`; sus huellas quedan en `mods.lock.json`.
- Un `.jar` propio: súbelo a `extra/mods/` (también `extra/resourcepacks/` y `extra/shaderpacks/`).

## Configuraciones

Todo lo que esté en `overrides/` se copia a la carpeta del juego (`config/`, `emotes/`, `options.txt`, ...). Se reescribe en cada actualización, salvo lo listado en `soloUnaVez` de `pack.json` (opciones personales como `options.txt`, que solo se ponen la primera vez).

## Qué toca el launcher

Solo lo que él mismo instaló. Los mods que un jugador agregue por su cuenta no se borran ni se modifican.

## Archivos

| Archivo | Para qué |
|---|---|
| `mods.txt` | lista de mods (lo único que normalmente editas) |
| `pack.json` | nombre, versión de Minecraft/Fabric, servidor, RAM por defecto |
| `overrides/` | configuraciones |
| `extra/` | jars alojados aquí |
| `manifest.json` | **generado**, no editar |
| `mods.lock.json` | **generado**, huellas de links directos |
| `launcher.json` | versión del `.exe` para que se actualice solo |

> No subir contraseñas ni tokens: este repositorio es público.
