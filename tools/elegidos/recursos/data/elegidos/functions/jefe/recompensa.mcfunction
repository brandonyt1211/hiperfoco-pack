# Botín del Heraldo del Eco. Equilibrado para el inicio del mundo (Improved Mobs 3-4, edad del hierro)
# y sin diamante ni netherita (están bloqueados para equipo). Lo recibe cada jugador cerca de la arena;
# quien hizo más daño en el combate (MVP) se lleva un extra.
tag @a remove eco_premiado
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run tag @a[distance=..96,gamemode=!spectator] add eco_premiado
execute as @a[tag=eco_premiado] run function elegidos:recompensa/dar
function elegidos:recompensa/mvp
tag @a remove eco_premiado
stopsound @a music
tellraw @a [{"text":"[Elegidos] ","color":"light_purple"},{"text":"El Heraldo del Eco cayó. Pero en la lista hay un nombre que nadie puede leer...","color":"gray","italic":true}]
