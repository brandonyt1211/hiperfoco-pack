# Prepara una prueba donde está quien prueba (no toca la arena real ni a otros jugadores)
function elegidos:prueba/limpiar
summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_prueba","eco_prueba_obj"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,DisabledSlots:4144959}
tp @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] ~ ~ ~ ~ 0
tag @a remove eco_lider
tag @s add eco_lider
tag @a remove eco_probador
tag @s add eco_probador
scoreboard players set #prueba eco_var 1
