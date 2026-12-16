# Todos los jugadores (no espectadores) quedan en el Santuario al empezar
execute at @e[type=minecraft:armor_stand,tag=eco_p_santuario,limit=1] run tp @a[gamemode=!spectator] ~ ~ ~
effect give @a minecraft:resistance 50 4 true
effect give @a minecraft:fire_resistance 50 0 true
schedule function elegidos:evento/despertar_3 1s
