# Dimensión espejo: caleidoscopio, náusea y tres copias falsas; el real se esconde entre ellas
scoreboard players set @s eco_t 0
particle minecraft:witch ~ ~1 ~ 0.6 1 0.6 0 60 force
particle minecraft:reverse_portal ~ ~1 ~ 1 1 1 0.3 80 force
playsound minecraft:entity.illusioner.cast_spell hostile @a ~ ~ ~ 2 0.6
playsound minecraft:entity.illusioner.mirror_move hostile @a ~ ~ ~ 2 0.8
playsound minecraft:block.amethyst_block.resonate hostile @a ~ ~ ~ 2 0.5
function elegidos:anim/kaleido
effect give @a[distance=..14,gamemode=!spectator,gamemode=!creative] minecraft:nausea 6 0 true
effect give @a[distance=..14,gamemode=!spectator,gamemode=!creative] minecraft:darkness 2 0 true
summon minecraft:marker ^4 ^ ^ {Tags:["eco_pos"]}
summon minecraft:marker ^-4 ^ ^ {Tags:["eco_pos"]}
summon minecraft:marker ^ ^ ^4 {Tags:["eco_pos"]}
summon minecraft:marker ^ ^ ^-4 {Tags:["eco_pos"]}
tag @e[type=minecraft:marker,tag=eco_pos,sort=random,limit=1] add eco_pos_real
tp @s @e[type=minecraft:marker,tag=eco_pos_real,limit=1]
execute if entity @s[tag=!eco_espejo_prueba] at @e[type=minecraft:marker,tag=eco_pos,tag=!eco_pos_real] run summon minecraft:illusioner ~ ~ ~ {Tags:["eco_temp","eco_ilusion","eco_nuevo"],CustomName:'{"text":"Espejo del Eco","color":"aqua","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,Health:1.0f,HandItems:[{id:"minecraft:bow",Count:1b},{}],HandDropChances:[0.0f,0.0f],DeathLootTable:"minecraft:empty"}
execute if entity @s[tag=eco_espejo_prueba] at @e[type=minecraft:marker,tag=eco_pos,tag=!eco_pos_real] run summon minecraft:illusioner ~ ~ ~ {Tags:["eco_temp","eco_ilusion","eco_prueba_obj","eco_nuevo"],CustomName:'{"text":"Espejo del Eco","color":"aqua","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,Health:1.0f,NoAI:1b,HandItems:[{id:"minecraft:bow",Count:1b},{}],HandDropChances:[0.0f,0.0f],DeathLootTable:"minecraft:empty"}
execute at @e[type=minecraft:marker,tag=eco_pos] run particle minecraft:poof ~ ~1 ~ 0.3 0.6 0.3 0.02 15 force
scoreboard players set @e[tag=eco_nuevo] eco_vida 200
tag @e[tag=eco_nuevo] remove eco_nuevo
kill @e[type=minecraft:marker,tag=eco_pos]
