function elegidos:prueba/_punto
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] positioned ^ ^ ^7 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe_prueba","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,HandItems:[{id:"minecraft:netherite_sword",Count:1b},{}],ArmorItems:[{},{},{},{}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @a[tag=eco_lider,limit=1]
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run function elegidos:fase2/preparar
tellraw @s {"text":"[Elegidos] Prueba de la fase 2 (30 s): el jefe se rompe, sale su forma gigante, libera a los Espejos y uno lanza la Dimensión espejo. Nada ataca.","color":"aqua"}
icinematics play elegidos/prueba_fase2 @s
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 2500ms
schedule function elegidos:fase2/romper 90t
schedule function elegidos:fase2/espejos 9s
schedule function elegidos:prueba/fase2_fin 15s
schedule function elegidos:prueba/fase2_ilusion 18s
schedule function elegidos:prueba/limpiar 30s
