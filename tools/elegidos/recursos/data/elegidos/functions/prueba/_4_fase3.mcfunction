function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba 4/5: fase 2 superada → fase 3 (26 s).","color":"aqua"}
execute positioned ^ ^ ^8 run summon minecraft:iron_golem ~ ~ ~ {Tags:["eco_jefe","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco, Quebrado","color":"dark_aqua","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,PlayerCreated:0b,Health:20.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d}],DeathLootTable:"minecraft:empty"}
function elegidos:prueba/_fase
scoreboard players set #fase eco_var 2
execute as @e[type=minecraft:iron_golem,tag=eco_jefe,limit=1] at @s run function elegidos:fase/caer
