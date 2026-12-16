# Salto de fase: aparece a la espalda de un jugador al azar
scoreboard players set #salto eco_t 0
particle minecraft:reverse_portal ~ ~1 ~ 0.4 1 0.4 0.1 40 force
execute at @r[distance=..40,gamemode=!spectator,gamemode=!creative] run tp @s ^ ^ ^-2 facing ^ ^1 ^
execute at @s run particle minecraft:reverse_portal ~ ~1 ~ 0.4 1 0.4 0.1 40 force
execute at @s run playsound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 1.5 0.6
