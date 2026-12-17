# Detiene todo el evento del jefe: aviso, rayo, cinemáticas pendientes y combate.
function elegidos:evento/_detener
tellraw @s {"text":"[Elegidos] Evento del jefe cancelado. Para empezar de nuevo: /function elegidos:evento/aviso","color":"yellow"}
