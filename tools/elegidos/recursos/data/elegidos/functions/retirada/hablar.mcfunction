execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run function elegidos:voz/h18
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:sculk_soul ~ ~7 ~ 1.5 2 1.5 0.02 30 force
schedule function elegidos:retirada/portal 176t
