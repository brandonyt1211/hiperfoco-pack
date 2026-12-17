# Los Elegidos del Caos: eventos, cinemáticas y jefe

Todo viene en el mod `extra/mods/elegidos-del-caos.jar`, que el launcher instala a los jugadores y Hiperfoco Sync al servidor. Las cinemáticas usan **ImmersiveCinematics** (en `mods.txt`), así que se ven con las texturas reales del pack y las skins de cada jugador.

Los comandos son para administradores (op). Ayuda en el juego: `/function elegidos:ayuda`.

## Episodio 1 (Santuario)

| Comando | Qué hace |
| --- | --- |
| `/function elegidos:puntos/santuario` | Marca el Santuario donde estás parado, mirando hacia la escena. |
| `/function elegidos:evento/despertar` | Lleva a todos al Santuario y pone la cinemática del episodio 1 (la cámara se queda en Kenji_Nak cuando habla). |

## Evento del jefe, en orden

| Paso | Comando | Qué pasa |
| --- | --- | --- |
| 1 | `/function elegidos:puntos/arena` | En el centro de la montaña, mirando hacia donde quieres que salga el jefe. Una vez; se puede volver a marcar. |
| 2 | `/function elegidos:evento/aviso` | En el pueblo, con todos mirándote. Cinemática de 12 s centrada en ti mientras hablas (y un plano de los jugadores). Al terminar: coordenadas, **waypoint de JourneyMap** en el chat, rayo magenta en la montaña y distancia en pantalla. |
| 3 | *(solo)* | Cuando alguien pisa el centro, todos quedan reunidos frente al lugar y empieza la presentación: el Heraldo sale del suelo, agarra al zombi bebé y lo borra. Diálogo y **fase 1**. |
| 4 | *(solo)* | Al vaciar la barra: cinemática de 20 s. Todos quedan **reunidos delante del jefe, mirándolo**; la cámara está en él mientras habla; se rompe y sale el **Heraldo Quebrado** (fase 2). |
| 5 | *(solo)* | Igual al vaciar la fase 2: sube el titán con **vida doble** y los Espejos (fase 3). |
| 6 | *(solo)* | Al bajar de 60 en la fase 3: cae de rodillas, todos reunidos delante, cámara en él mientras dice «¡VOLVERÉ!», se va por un portal; luego la victoria (la cámara en los jugadores) y la recompensa. |
| — | `/function elegidos:evento/cancelar` | Detiene todo y deja listo para volver a empezar desde el paso 2. |

## Pruebas (solo tú, donde estás)

Versión final de cada parte, puesta delante de ti: nada ataca, no mueve a nadie más y todo se borra solo. No funcionan mientras haya un aviso o un jefe real en curso.

| Orden | Comando | Qué se ve |
| --- | --- | --- |
| — | `/function elegidos:prueba/0_todo` | Las cinco seguidas, en orden (unos 2 min 40 s). |
| 1 | `/function elegidos:prueba/1_aviso` | El aviso de Kenji (12 s), con la cámara en ti. |
| 2 | `/function elegidos:prueba/2_presentacion` | Presentación y fase 1: el jefe sale del suelo y borra al zombi bebé (47 s). |
| 3 | `/function elegidos:prueba/3_fase2` | Fase 1 superada → sale el Heraldo Quebrado (25 s). |
| 4 | `/function elegidos:prueba/4_fase3` | Fase 2 superada → sube el titán con vida doble y los Espejos (26 s). |
| 5 | `/function elegidos:prueba/5_victoria` | «¡VOLVERÉ!», el portal y la victoria (38 s). |
| 6 | `/function elegidos:prueba/6_recompensa` | Te da a ti el botín normal y el del MVP (ítems de verdad), para revisarlo. |
| — | `/function elegidos:prueba/parar` | Detiene la prueba en curso y la borra. |

En el evento real también sirven `prueba/llegar` (te lleva al centro y despierta al jefe) y `prueba/saltar_fase` (le deja casi sin vida para ver el cambio de fase enseguida).

El `evento/jefe` antiguo se borró.

## 3. El jefe: Heraldo del Eco

**Historia.** Antes de este mundo existió el Mundo Cero. Su guardián, el Heraldo, era el primero de los elegidos. Cuando el dios nuevo lo borró todo, el Heraldo quedó atrapado bajo la roca convertido en un error, con hambre de todo lo que sí existe. En la presentación hay un zombi bebé perdido en la arena: el Heraldo sale del suelo bajo él, lo agarra y lo convierte en un cubo de textura faltante.

**Tres formas, tres voces** (modelos propios con Entity Model Features, reconocidos por el nombre):

| Fase | Forma | Vida | Voz | Habilidades |
| --- | --- | --- | --- | --- |
| 1 | **Heraldo del Eco**: figura de vacío glitch, tamaño de jugador | 400 | relajada | Pulso del Eco · Salto de fase · Ecos menores (vex) |
| 2 | **Heraldo Quebrado**: coloso agrietado del alto de un gólem de hierro, brazos larguísimos y un solo ojo | 400 | un poco más grave | Camina hacia el más cercano y **golpea con los puños** (te lanza) · Pulso · Lluvia de textura. **Sin esbirros** |
| 3 | **Heraldo Despierto**: el titán de 12 bloques | **800 (el doble)** | grave de jefe del inframundo | Pisotones · Pulso · Lluvia · **Espejos del Eco** y **ecos (vex)** |

**Fase vencida.** Cuando la barra de la fase 1 o 2 se vacía, el jefe se queda quieto, se dobla hacia delante entre sacudidas de glitch, la barra se drena con sonido, sale «FASE N SUPERADA» y dice su frase («Interesante… muy interesante» / «No… todavía no»). A los 5 s se rompe y empieza la siguiente forma, cuya barra se vuelve a llenar. En la fase 3 aparece «¡VIDA DOBLE!». Si un golpe enorme lo mata de una vez, la animación sale igual. En la fase 3, al bajar de 60, cae de rodillas, dice «¡VOLVERÉ!» y se va por un portal.

**Botín** (pensado para Improved Mobs 3-4, o sea comienzo del mundo, y sin diamante ni netherita). Cada jugador cerca de la arena recibe:

- **Hoja del Eco**: espada de acero de Mythic Metals (un paso sobre el hierro), con Irrompibilidad II.
- Un **artefacto al azar** (Artifacts): zapatos de deporte, garras de rapidez, bufanda de la suerte, gafas de visión nocturna, nube embotellada, zapatillas de conejito, calavera de obsidiana, garras de excavación, sombrero de paja, garras antiempuje, paraguas, gafas de buceo o aletas.
- Tótem de la inmortalidad, 2 manzanas doradas, 2 pergaminos para volver (Waystones), una mochila (Sophisticated Backpacks) y 20 niveles.

**MVP** (quien hizo más daño cuerpo a cuerpo en el combate): además, el **Núcleo del Eco** (estrella del Nether, para un faro), un **artefacto raro** (corazón de cristal, guante del poder, guante vampírico, collar de rayos o de fuego) y un contenedor de corazón (Paraglider). Se anuncia en pantalla. Las tablas de artefactos están en `tools/elegidos/recursos/data/elegidos/loot_tables/recompensa/`.

Quien esté en creativo o espectador no recibe daño de las habilidades: para pelear, Kenji_Nak debe estar en supervivencia. Como el servidor no conserva el inventario, conviene avisar antes del combate.

## 4. Cambiar algo

Las fuentes están en `tools/elegidos/`:

- `gen_cinematicas.py`: guiones de las cinemáticas (cámaras, subtítulos, sonidos).
- `recursos/data/elegidos/functions/`: eventos y comportamiento del jefe.
- `textura_jefe.py`: dibujo del jefe.

Para regenerar los recursos: `sh tools/elegidos/armar.sh` (Python con Pillow). El jar lo compila la Action «Compilar mods» al subir cambios en `tools/elegidos/`. Las texturas y modelos van en un paquete de recursos integrado y siempre activo, «Los Elegidos del Caos», que queda por encima de Fresh Animations. En el juego, `/icinematics validate elegidos/despertar` revisa un guion.

## 5. Grabar la serie

**Replay Mod** y **ReplayModCinematics** vienen solo para jugadores. Quien grabe necesita FFmpeg instalado para exportar el video.

## 6. Personajes y transformaciones (solo admin)

- **Personajes propios (como las nutrias de DEDsafío)**: mod *Customizable Player Models*. Crea o importa el modelo en su editor (Opciones › Personalización de skin › botón CPM), expórtalo como *Base64* y aplícalo con `/cpm setskin -f <jugador> <código>`. `-f` lo deja fijo; `/cpm setskin -r <jugador>` lo quita. Ayuda en el juego: `/function elegidos:personaje/ayuda`.
- **Transformarse en mobs**: mod *Woodwalkers*. Una vez: `/function elegidos:forma/configurar` (solo Kenji_Nak puede transformarse). Luego `/walkers switchShape Kenji_Nak <mob>` o `/function elegidos:forma/ayuda`.
- **Voces**: las tomas originales están en `tools/elegidos/voces/tomas/`. La Action «Voces de Los Elegidos del Caos» sin enlaces las vuelve a cortar y procesar (velocidad, efectos) sin gastar créditos de ElevenLabs.
