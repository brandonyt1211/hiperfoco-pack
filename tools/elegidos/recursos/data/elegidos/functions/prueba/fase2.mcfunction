# Prueba (unos 28 s): el jefe de la fase 1 cae (animación de fase vencida) y sale el Heraldo Quebrado. Nada ataca.
function elegidos:prueba/_punto
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] positioned ^ ^ ^7 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe_prueba","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,HandItems:[{id:"minecraft:netherite_sword",Count:1b},{}],ArmorItems:[{},{},{},{}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @a[tag=eco_lider,limit=1]
tellraw @s {"text":"[Elegidos] Prueba de la fase 2: el jefe cae (fase 1 superada), se rompe y sale el Heraldo Quebrado. Nada ataca.","color":"aqua"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run function elegidos:prueba/caer
scoreboard players set #pfase eco_var 1
schedule function elegidos:prueba/fase2_b 95t
