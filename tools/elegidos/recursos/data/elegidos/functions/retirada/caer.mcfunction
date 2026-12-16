# Golpe al caer de rodillas
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:explosion ~ ~0.5 ~ 3 0.3 3 0 12 force
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:campfire_cosy_smoke ~ ~0.3 ~ 4 0.2 4 0.02 60 force
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:dust 0.7 0 1 2 ~ ~6 ~ 2 4 2 0 200 force
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:entity.iron_golem.death hostile @a[distance=..80] ~ ~ ~ 3 0.5
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:block.anvil.land hostile @a[distance=..80] ~ ~ ~ 2 0.5
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:entity.generic.explode hostile @a[distance=..80] ~ ~ ~ 2 0.6
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run effect give @a[distance=..60] minecraft:slowness 3 1 true
schedule function elegidos:retirada/hablar 45t
