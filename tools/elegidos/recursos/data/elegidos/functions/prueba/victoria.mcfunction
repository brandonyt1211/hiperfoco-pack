tag @a remove eco_lider
tag @s add eco_lider
function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba del final aquí, solo para ti (36 s): el titán cae de rodillas, dice «Volveré», abre un portal y se retira; luego la cinemática de victoria.","color":"aqua"}
execute positioned ^ ^ ^16 rotated ~180 0 run function elegidos:retirada/_vencido
tag @e[type=minecraft:giant,tag=eco_vencido] add eco_prueba_obj
function elegidos:retirada/caer
schedule function elegidos:prueba/victoria_2 19s
schedule function elegidos:prueba/limpiar 38s
