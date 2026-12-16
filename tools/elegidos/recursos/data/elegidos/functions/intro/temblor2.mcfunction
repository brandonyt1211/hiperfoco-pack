execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:block minecraft:stone ~ ~0.1 ~ 1.8 0 1.8 0 50 force
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:entity.warden.dig hostile @a ~ ~ ~ 1.5 0.5
execute as @e[type=minecraft:chicken,tag=eco_pollo,limit=1] at @s run tp @s ~ ~ ~ ~180 ~
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:entity.chicken.hurt neutral @a ~ ~ ~ 1 1.2
schedule function elegidos:intro/temblor3 2s
