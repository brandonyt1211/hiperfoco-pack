# Prueba (unos 36 s): el Heraldo Quebrado cae (fase 2 superada), se rompe y sube el titán con vida doble y sus Espejos. Nada ataca.
function elegidos:prueba/_punto
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] positioned ^ ^ ^8 run summon minecraft:iron_golem ~ ~ ~ {Tags:["eco_jefe_prueba","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco, Quebrado","color":"dark_aqua","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,PlayerCreated:0b,Health:400.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:iron_golem,tag=eco_jefe_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @a[tag=eco_lider,limit=1]
tellraw @s {"text":"[Elegidos] Prueba de la fase 3: el Heraldo Quebrado cae (fase 2 superada), se rompe, sube el titán con vida doble y libera a los Espejos. Nada ataca.","color":"aqua"}
execute as @e[type=minecraft:iron_golem,tag=eco_jefe_prueba,limit=1] at @s run function elegidos:prueba/caer
scoreboard players set #pfase eco_var 2
schedule function elegidos:prueba/fase3_b 95t
