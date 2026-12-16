tag @e[type=minecraft:chicken,tag=eco_pollo] add eco_agarrado
data merge entity @e[type=minecraft:chicken,tag=eco_pollo,limit=1] {NoGravity:1b}
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:entity.chicken.hurt neutral @a ~ ~ ~ 1.5 1.4
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:cloud ~ ~0.3 ~ 0.2 0.2 0.2 0.02 8 force
