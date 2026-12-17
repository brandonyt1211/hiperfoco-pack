# Los Elegidos del Caos: eventos, cinemáticas y jefe

Todo viene en el mod `extra/mods/elegidos-del-caos.jar`, que el launcher instala a los jugadores y Hiperfoco Sync al servidor. Las cinemáticas usan **ImmersiveCinematics** (en `mods.txt`), así que se ven con las texturas reales del pack y las skins de cada jugador.

Los comandos son para administradores (op). Ayuda en el juego: `/function elegidos:ayuda`.

## 0. Probar antes de elegir el lugar

Reproduce la cinemática **solo para ti, donde estás parado y hacia donde miras**: no marca puntos, no mueve a nadie ni cambia el clima. Prueba en varios sitios y quédate con el que mejor se vea.

| Comando | Duración |
| --- | --- |
| `/function elegidos:prueba/despertar` | 40 s (la cámara te enfoca a ti al final) |
| `/function elegidos:prueba/jefe` | 47 s (historia del jefe, el zombi bebé perdido, el jefe sale rompiendo el suelo, lo agarra y lo convierte en cubo error; nada ataca y todo se borra solo) |
| `/function elegidos:prueba/fase2` | 28 s (el jefe de la fase 1 cae: «FASE 1 SUPERADA», se dobla entre glitches y se rompe; sale el **Heraldo Quebrado**, del alto de un gólem; nada ataca) |
| `/function elegidos:prueba/fase3` | 36 s (el Quebrado cae: «FASE 2 SUPERADA»; sube el titán con «¡VIDA DOBLE!», libera a los Espejos y uno lanza la Dimensión espejo; nada ataca) |
| `/function elegidos:prueba/voz` | 12 s: prueba rápida de las voces (narrador, Kenji_Nak, Heraldo fase 1 y fase 2) |
| `/function elegidos:prueba/victoria` | 32 s (el titán cae de rodillas, dice «Volveré», abre un portal y se retira por él; luego la cinemática de victoria) |

Las pruebas se pueden saltar manteniendo la tecla de saltar cinemática.

## 1. Marcar los lugares (una sola vez)

| Comando | Qué hace |
| --- | --- |
| `/function elegidos:puntos/santuario` | Marca el Santuario donde estás parado. Mira hacia la escena: las cámaras se orientan con tu mirada. |
| `/function elegidos:puntos/arena` | Marca la arena del jefe (ponla en la montaña; se puede volver a marcar cuando quieras). El centro es el punto donde estás; el jefe sale 4 bloques delante. |

Cada punto es un soporte de armadura invisible (las cámaras lo siguen) y deja su chunk siempre cargado. Los puntos marcados con la versión anterior se convierten solos.

## 2. Activar los eventos

**Orden del evento del jefe (nuevo):**

1. `/function elegidos:puntos/arena` en el centro de la montaña (una vez).
2. Reúne a todos en el pueblo central (spawn) y escribe `/function elegidos:evento/aviso`: título «⚠ AMENAZA LOCALIZADA», Kenji_Nak dice «Escuchen todos. Encontramos una amenaza en las montañas.» y «Les marqué el lugar en el mapa…». En el chat salen las coordenadas y un **waypoint de JourneyMap para clicar**. En la arena se levanta un rayo magenta visible desde lejos y cada jugador ve en la barra cuántos bloques le faltan.
3. Al llegar no hay nada, solo un zombi bebé perdido. Cuando alguien pisa el centro (5 bloques), arranca solo: cinemática, el Heraldo sale del suelo, agarra al zombi, lo borra y empieza la fase 1.
4. Fase 1 → al vaciar su barra: animación de fase vencida → fase 2 (Quebrado) → animación de fase vencida → fase 3 (titán, vida doble, Espejos y esbirros) → «¡VOLVERÉ!» y victoria.

`/function elegidos:amenaza/cancelar` quita el aviso, el rayo y el arranque automático.


| Comando | Qué pasa |
| --- | --- |
| `/function elegidos:evento/despertar` | Aviso en pantalla, a los 3 s **todos los jugadores se teletransportan al Santuario** y empieza la cinemática del episodio 1 (40 s). Al revelar a quien activó el evento, cae la noche con tormenta. Al final vuelve el día. |
| `/function elegidos:evento/jefe` | (Forma antigua, sin viaje) aviso, a los 3 s **todos van a la arena**, cinemática y combate. |
| `/function elegidos:jefe/cancelar` | Detiene el combate y quita al jefe. |

Quien escribe el comando es el «director»: la cámara del despertar lo enfoca a él y los efectos únicos salen de él. Los espectadores no se mueven. Solo ven la cinemática quienes estén cerca del punto (48 bloques en el Santuario, 64 en la arena); como el evento los teletransporta, son todos.

## 3. El jefe: Heraldo del Eco

**Historia.** Antes de este mundo existió el Mundo Cero. Su guardián, el Heraldo, era el primero de los elegidos. Cuando el dios nuevo lo borró todo, el Heraldo quedó atrapado bajo la roca convertido en un error, con hambre de todo lo que sí existe. En la presentación hay un zombi bebé perdido en la arena: el Heraldo sale del suelo bajo él, lo agarra y lo convierte en un cubo de textura faltante.

**Tres formas, tres voces** (modelos propios con Entity Model Features, reconocidos por el nombre):

| Fase | Forma | Vida | Voz | Habilidades |
| --- | --- | --- | --- | --- |
| 1 | **Heraldo del Eco**: figura de vacío glitch, tamaño de jugador | 400 | relajada | Pulso del Eco · Salto de fase · Ecos menores (vex) |
| 2 | **Heraldo Quebrado**: coloso agrietado del alto de un gólem de hierro, brazos larguísimos y un solo ojo | 400 | un poco más grave | Camina hacia el más cercano y **golpea con los puños** (te lanza) · Pulso · Lluvia de textura. **Sin esbirros** |
| 3 | **Heraldo Despierto**: el titán de 12 bloques | **800 (el doble)** | grave de jefe del inframundo | Pisotones · Pulso · Lluvia · **Espejos del Eco** y **ecos (vex)** |

**Fase vencida.** Cuando la barra de la fase 1 o 2 se vacía, el jefe se queda quieto, se dobla hacia delante entre sacudidas de glitch, la barra se drena con sonido, sale «FASE N SUPERADA» y dice su frase («Interesante… muy interesante» / «No… todavía no»). A los 5 s se rompe y empieza la siguiente forma, cuya barra se vuelve a llenar. En la fase 3 aparece «¡VIDA DOBLE!». Si un golpe enorme lo mata de una vez, la animación sale igual. En la fase 3, al bajar de 60, cae de rodillas, dice «¡VOLVERÉ!» y se va por un portal.

Al morir: cinemática de victoria con gancho al episodio 2 y recompensa para quien esté en la arena (estrella del Nether, tótem y 30 niveles).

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
