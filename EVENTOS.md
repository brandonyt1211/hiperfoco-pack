# Los Elegidos del Caos: eventos, cinemáticas y jefe

Todo viene en el mod `extra/mods/elegidos-del-caos.jar`, que el launcher instala a los jugadores y Hiperfoco Sync al servidor. Las cinemáticas usan **ImmersiveCinematics** (en `mods.txt`), así que se ven con las texturas reales del pack y las skins de cada jugador.

Los comandos son para administradores (op). Ayuda en el juego: `/function elegidos:ayuda`.

## 0. Probar antes de elegir el lugar

Reproduce la cinemática **solo para ti, donde estás parado y hacia donde miras**: no marca puntos, no mueve a nadie ni cambia el clima. Prueba en varios sitios y quédate con el que mejor se vea.

| Comando | Duración |
| --- | --- |
| `/function elegidos:prueba/despertar` | 40 s (la cámara te enfoca a ti al final) |
| `/function elegidos:prueba/jefe` | 47 s (historia del jefe, la gallina, el jefe sale rompiendo el suelo, la agarra y la convierte en cubo error; nada ataca y todo se borra solo) |
| `/function elegidos:prueba/fase2` | 30 s (el jefe se rompe en cubos error, sale su forma gigante, libera a los Espejos y uno lanza la Dimensión espejo; nada ataca) |
| `/function elegidos:prueba/voz` | 12 s: prueba rápida de las voces (narrador, Kenji_Nak, Heraldo fase 1 y fase 2) |
| `/function elegidos:prueba/victoria` | 32 s (el titán cae de rodillas, dice «Volveré», abre un portal y se retira por él; luego la cinemática de victoria) |

Las pruebas se pueden saltar manteniendo la tecla de saltar cinemática.

## 1. Marcar los lugares (una sola vez)

| Comando | Qué hace |
| --- | --- |
| `/function elegidos:puntos/santuario` | Marca el Santuario donde estás parado. Mira hacia la escena: las cámaras se orientan con tu mirada. |
| `/function elegidos:puntos/arena` | Marca la arena del jefe. Los jugadores aparecen 6 bloques detrás del punto y el jefe 4 bloques delante. |

Cada punto es un soporte de armadura invisible (las cámaras lo siguen) y deja su chunk siempre cargado. Los puntos marcados con la versión anterior se convierten solos.

## 2. Activar los eventos

| Comando | Qué pasa |
| --- | --- |
| `/function elegidos:evento/despertar` | Aviso en pantalla, a los 3 s **todos los jugadores se teletransportan al Santuario** y empieza la cinemática del episodio 1 (40 s). Al revelar a quien activó el evento, cae la noche con tormenta. Al final vuelve el día. |
| `/function elegidos:evento/jefe` | Aviso, a los 3 s **todos van a la arena**, cinemática con la historia del jefe y su aparición (47 s) y empieza el combate. |
| `/function elegidos:jefe/cancelar` | Detiene el combate y quita al jefe. |

Quien escribe el comando es el «director»: la cámara del despertar lo enfoca a él y los efectos únicos salen de él. Los espectadores no se mueven. Solo ven la cinemática quienes estén cerca del punto (48 bloques en el Santuario, 64 en la arena); como el evento los teletransporta, son todos.

## 3. El jefe: Heraldo del Eco

**Historia.** Antes de este mundo existió el Mundo Cero. Su guardián, el Heraldo, era el primero de los elegidos. Cuando el dios nuevo lo borró todo, el Heraldo quedó atrapado bajo la roca convertido en un error, con hambre de todo lo que sí existe. En la presentación aparece una gallina en la arena: el Heraldo sale del suelo bajo ella, la agarra y la convierte en un cubo de textura faltante, que absorbe como su núcleo.

**Formas.** Fase 1: esqueleto oscuro y sencillo, apenas brillan los ojos (parece fácil). Fase 2: se rompe en cubos error y de la tierra sale **el Heraldo Despierto**, un titán de unos 12 bloques con modelo propio (Entity Model Features): armadura de placas con venas de energía, núcleo de cubo error en el pecho que late y se agranda al recibir golpes, puños de cubo error, púas en la espalda, una corona de cubos que gira sobre su cabeza y un anillo de cubos que orbita su torso. Camina hacia el jugador más cercano y da pisotones. Los Espejos del Eco tienen la misma piel corrupta.

Sale rompiendo el suelo: las losas se levantan quebradas, saltan escombros y queda un hoyo. Esqueleto del Mundo Cero con textura propia (Entity Texture Features la reconoce por el nombre), 600 de vida, espada de netherita sellada y barra de jefe.

| Fase | Vida | Habilidades |
| --- | --- | --- |
| 1 | 600–301 | **Pulso del Eco** cada 6 s (anillo magenta 1 s antes; 8 de daño y lanzamiento a 7 bloques) · **Salto de fase** cada 10 s (aparece a la espalda de un jugador) · **Ecos menores** cada 15 s (3 vex de 20 s) |
| 2 | 300–121 | Cinemática corta y libera a **dos Espejos del Eco** (mini jefes ilusionadores de 80 de vida que salen del suelo). Cada 8 s cada Espejo abre la **Dimensión espejo**: anillo de cristales que gira, náusea, y tres copias falsas; el real se esconde entre ellas. El jefe va más rápido, pulso cada 4,5 s, 4 ecos y **Lluvia de textura** (marca el suelo bajo cada jugador y golpea ahí 1,5 s después) |
| 3 | 120–0 | Fuerza y brillo, aún más rápido, pulso cada 3 s |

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
