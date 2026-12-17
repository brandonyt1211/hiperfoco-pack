execute as @e[tag=eco_cayendo,limit=1] at @s run tp @s ~-0.15 ~ ~0.1
execute as @e[tag=eco_cayendo,limit=1] at @s run particle minecraft:dust 0 0 0 1.4 ~ ~1.2 ~ 0.5 0.8 0.5 0 25 force
execute if score #caer_t eco_t matches ..6 run schedule function elegidos:fase/espasmo 9t
