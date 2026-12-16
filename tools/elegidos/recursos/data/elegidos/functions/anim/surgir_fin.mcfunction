tag @s remove eco_surge
data merge entity @s {NoGravity:0b}
execute if entity @s[tag=!eco_prueba_obj] run data merge entity @s {Invulnerable:0b}
execute if entity @s[tag=eco_surge_ai,tag=!eco_prueba_obj] run data merge entity @s {NoAI:0b}
particle minecraft:block minecraft:dirt ~ ~0.3 ~ 0.8 0.3 0.8 0 40 force
particle minecraft:poof ~ ~0.3 ~ 0.8 0.1 0.8 0.04 20 force
playsound minecraft:entity.warden.emerge hostile @a ~ ~ ~ 1.5 1.1
scoreboard players set @s eco_t 0
