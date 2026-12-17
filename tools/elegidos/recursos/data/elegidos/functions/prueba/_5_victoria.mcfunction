function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba 5/5: «¡Volveré!» y victoria (38 s).","color":"aqua"}
execute positioned ^ ^ ^16 run summon minecraft:giant ~ ~ ~ {Tags:["eco_jefe","eco_prueba_obj","eco_titan_prueba"],CustomName:'{"text":"Heraldo del Eco, Despierto","color":"dark_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,Health:50.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:800.0d}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:giant,tag=eco_titan_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @p[tag=eco_probador] feet
execute as @e[type=minecraft:giant,tag=eco_titan_prueba,limit=1] at @s rotated as @s run function elegidos:retirada/rendirse
tag @e[type=minecraft:giant,tag=eco_vencido] add eco_prueba_obj
schedule function elegidos:prueba/victoria_2 19s
schedule function elegidos:prueba/limpiar 38s
