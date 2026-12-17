tellraw @s {"text":"=== Los Elegidos del Caos: evento del jefe, en orden ===","color":"light_purple","bold":true}
tellraw @s [{"text":"1. ","color":"gray"},{"text":"/function elegidos:puntos/arena","color":"aqua"},{"text":"  en el centro de la montaña, mirando hacia donde quieres que salga el jefe (una vez; se puede volver a marcar).","color":"white"}]
tellraw @s [{"text":"2. ","color":"gray"},{"text":"/function elegidos:evento/aviso","color":"aqua"},{"text":"  en el pueblo, con todos mirándote: cinemática de Kenji, waypoint de JourneyMap y rayo en la montaña.","color":"white"}]
tellraw @s [{"text":"3. ","color":"gray"},{"text":"(solo) ","color":"dark_gray"},{"text":"al pisar alguien el centro: presentación, fase 1 → fase 2 → fase 3 → «¡Volveré!» → victoria.","color":"white"}]
tellraw @s [{"text":"   ","color":"gray"},{"text":"/function elegidos:evento/cancelar","color":"red"},{"text":"  lo detiene todo.","color":"white"}]
tellraw @s {"text":"=== Pruebas (solo tú, donde estás; versión final, nada ataca) ===","color":"green","bold":true}
tellraw @s [{"text":"/function elegidos:prueba/0_todo","color":"green"},{"text":"  todas seguidas, en orden (2 min 40 s)","color":"white"}]
tellraw @s [{"text":"prueba/1_aviso","color":"green"},{"text":" · ","color":"gray"},{"text":"prueba/2_presentacion","color":"green"},{"text":" · ","color":"gray"},{"text":"prueba/3_fase2","color":"green"},{"text":" · ","color":"gray"},{"text":"prueba/4_fase3","color":"green"},{"text":" · ","color":"gray"},{"text":"prueba/5_victoria","color":"green"}]
tellraw @s [{"text":"prueba/parar","color":"red"},{"text":" detiene la prueba · En el evento real: ","color":"gray"},{"text":"prueba/llegar","color":"green"},{"text":" · ","color":"gray"},{"text":"prueba/saltar_fase","color":"green"}]
tellraw @s [{"text":"Episodio 1: ","color":"gray"},{"text":"puntos/santuario","color":"aqua"},{"text":" · ","color":"gray"},{"text":"evento/despertar","color":"aqua"}]
