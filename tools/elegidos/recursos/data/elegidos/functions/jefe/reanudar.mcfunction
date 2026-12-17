# Empieza la fase 2: el Heraldo Quebrado termina de salir y su barra se llena
execute as @e[tag=eco_jefe,tag=eco_surge] at @s run function elegidos:anim/surgir_fin
data merge entity @e[tag=eco_jefe,limit=1] {Invulnerable:0b,NoGravity:0b}
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
scoreboard players set #lmax eco_var 400
function elegidos:fase/llenar_inicio
schedule function elegidos:jefe/reanudar_b 45t
