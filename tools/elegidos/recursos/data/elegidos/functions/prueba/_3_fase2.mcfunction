function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba 3/5: fase 1 superada → fase 2 (25 s).","color":"aqua"}
execute positioned ^ ^ ^7 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,Health:20.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d}],DeathLootTable:"minecraft:empty"}
function elegidos:prueba/_fase
scoreboard players set #fase eco_var 1
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] at @s run function elegidos:fase/caer
