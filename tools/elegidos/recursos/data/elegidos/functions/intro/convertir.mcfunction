# La gallina deja de existir: queda un cubo de textura faltante
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:dust 1 0 0.86 1.5 ~ ~0.3 ~ 0.3 0.3 0.3 0 60 force
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:dust 0 0 0 1.5 ~ ~0.3 ~ 0.3 0.3 0.3 0 60 force
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:item minecraft:feather ~ ~0.3 ~ 0.3 0.3 0.3 0.08 20 force
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:entity.chicken.death neutral @a ~ ~ ~ 1.5 0.6
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:block.amethyst_block.break hostile @a ~ ~ ~ 2 0.5
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:block.beacon.deactivate hostile @a ~ ~ ~ 2 1.6
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run summon minecraft:item_display ~ ~0.25 ~ {Tags:["eco_temp","eco_cubo_error","eco_cubo_nuevo"],item:{id:"minecraft:paper",Count:1b,tag:{CustomModelData:7001}},item_display:"none",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.05f,0.05f,0.05f]}}
execute if entity @e[type=minecraft:chicken,tag=eco_pollo,tag=eco_prueba_obj] run tag @e[tag=eco_cubo_nuevo] add eco_prueba_obj
scoreboard players set @e[tag=eco_cubo_nuevo] eco_vida 200
tag @e[tag=eco_cubo_nuevo] remove eco_cubo_nuevo
execute as @e[type=minecraft:chicken,tag=eco_pollo] at @s run tp @s ~ -400 ~
kill @e[type=minecraft:chicken,tag=eco_pollo]
