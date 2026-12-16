function elegidos:prueba/_punto
execute at @e[type=minecraft:marker,tag=eco_prueba,limit=1] positioned ^ ^ ^4 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe_prueba"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,NoAI:1b,Invulnerable:1b,PersistenceRequired:1b,HandItems:[{id:"minecraft:netherite_sword",Count:1b},{}],HandDropChances:[0.0f,0.0f],ArmorItems:[{},{},{},{}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @p
tellraw @s {"text":"[Elegidos] Prueba de la aparición del jefe aquí, solo para ti (25 s). El jefe de prueba no ataca y desaparece al terminar.","color":"aqua"}
icinematics play elegidos/prueba_jefe @s
schedule function elegidos:prueba/limpiar 27s
