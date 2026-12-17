# Un golpe enorme lo mató de una vez: aparece una copia caída en su lugar y la fase cae igual
scoreboard players set #vida eco_var 25
execute if score #fase eco_var matches 1 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe","eco_caido_nuevo"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,Health:20.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d}],DeathLootTable:"minecraft:empty"}
execute if score #fase eco_var matches 2 run summon minecraft:iron_golem ~ ~ ~ {Tags:["eco_jefe","eco_caido_nuevo"],CustomName:'{"text":"Heraldo del Eco, Quebrado","color":"dark_aqua","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Invulnerable:1b,PlayerCreated:0b,Health:20.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d}],DeathLootTable:"minecraft:empty"}
execute as @e[tag=eco_caido_nuevo,limit=1] at @s run function elegidos:fase/caer
tag @e[tag=eco_caido_nuevo] remove eco_caido_nuevo
