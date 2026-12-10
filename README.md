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

## El servidor también se sincroniza

El mod `Hiperfoco Sync` (en el servidor) lee este mismo repo cada vez que el servidor arranca: agrega, actualiza y quita mods, y si hubo cambios se reinicia solo una vez para cargarlos. Cada vez que cambies mods, reinicia el servidor desde el panel de DatHost.

Para que un mod **no** se instale en el servidor (shaders, minimapa, etc.), agrega `@cliente` al final de su línea en `mods.txt`:

```
https://modrinth.com/mod/sodium  @cliente
```

Para un `.jar` propio solo de cliente, súbelo a `extra/mods-cliente/`.

## Qué toca el launcher

Solo lo que él mismo instaló. Los mods que un jugador agregue por su cuenta no se borran ni se modifican.

## Mods solo del servidor y reglas

- Una línea de `mods.txt` terminada en `@servidor` se instala en el servidor pero **no** la descargan los jugadores (por ejemplo WorldEdit). También puedes subir un `.jar` a `extra/mods-servidor/`.
- Las reglas que se muestran antes de JUGAR están en `reglas.json` (título, intro y la lista `items` con `t` y `d`). Si cambias cualquier texto, todos tendrán que aceptarlas de nuevo la próxima vez que abran el launcher.

## Archivos

| Archivo | Para qué |
|---|---|
| `mods.txt` | lista de mods (lo único que normalmente editas) |
| `pack.json` | nombre, versión de Minecraft/Fabric, servidor, RAM por defecto |
| `overrides/` | configuraciones |
| `extra/` | jars alojados aquí (`mods/`, `mods-cliente/`, `resourcepacks/`, `shaderpacks/`) |
| `servidor/` | el mod Hiperfoco Sync para el servidor |
| `manifest.json` | **generado**, no editar |
| `mods.lock.json` | **generado**, huellas de links directos |
| `launcher.json` | versión del `.exe` para que se actualice solo |

> No subir contraseñas ni tokens: este repositorio es público.
