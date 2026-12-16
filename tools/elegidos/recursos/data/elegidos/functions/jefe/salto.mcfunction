# Salto de fase: deja una sombra de sí mismo y aparece a la espalda de un jugador
scoreboard players set #salto eco_t 0
summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_temp","eco_sombra","eco_nuevo"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',NoAI:1b,Invulnerable:1b,Silent:1b,ArmorItems:[{},{},{},{}],HandItems:[{},{}],DeathLootTable:"minecraft:empty"}
scoreboard players set @e[tag=eco_nuevo] eco_vida 14
tag @e[tag=eco_nuevo] remove eco_nuevo
particle minecraft:reverse_portal ~ ~1 ~ 0.4 1 0.4 0.1 40 force
execute at @r[distance=..40,gamemode=!spectator,gamemode=!creative] run tp @s ^ ^ ^-2 facing ^ ^1 ^
execute at @s run particle minecraft:reverse_portal ~ ~1 ~ 0.4 1 0.4 0.1 40 force
execute at @s run particle minecraft:dust 1 0 0.86 1.5 ~ ~1 ~ 0.3 0.8 0.3 0 30 force
execute at @s run playsound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 1.5 0.6
execute if predicate elegidos:mitad run tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Detrás de ti.","color":"white","italic":true,"bold":false}]
