# Sacudidas de glitch mientras está caído
scoreboard players add #caer_t eco_t 1
execute as @e[tag=eco_cayendo,limit=1] at @s run tp @s ~0.15 ~ ~-0.1
execute as @e[tag=eco_cayendo,limit=1] at @s run particle minecraft:dust 1 0 0.86 1.4 ~ ~1.2 ~ 0.5 0.8 0.5 0 25 force
execute as @e[tag=eco_cayendo,limit=1] at @s run particle minecraft:dust 0.3 0.9 1 1.2 ~ ~1.2 ~ 0.5 0.8 0.5 0 10 force
execute as @e[tag=eco_cayendo,limit=1] at @s run playsound minecraft:block.sculk_sensor.clicking hostile @a ~ ~ ~ 1.5 0.6
execute as @e[tag=eco_cayendo,limit=1] at @s run schedule function elegidos:fase/espasmo2 7t
