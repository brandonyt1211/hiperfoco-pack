scoreboard players remove @s eco_t 1
particle minecraft:dust 1 0 0.86 1.5 ~ ~0.1 ~ 0.9 0 0.9 0 6 force
particle minecraft:dust 0 0 0 1.5 ~ ~3 ~ 0.2 1.5 0.2 0 4 force
execute if score @s eco_t matches ..0 run function elegidos:jefe/marca_golpe
