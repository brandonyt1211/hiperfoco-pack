# El Heraldo se traga el cubo error: es su núcleo
tag @e[type=minecraft:item_display,tag=eco_cubo_error] add eco_absorbido
execute as @e[type=minecraft:item_display,tag=eco_cubo_error] run data merge entity @s {start_interpolation:0,interpolation_duration:12,transformation:{scale:[0f,0f,0f]}}
scoreboard players set @e[type=minecraft:item_display,tag=eco_cubo_error] eco_vida 14
execute as @e[tag=eco_jefe_intro,limit=1] at @s run particle minecraft:dust 1 0 0.86 2 ~ ~1.4 ~ 0.4 0.4 0.4 0 80 force
execute as @e[tag=eco_jefe_intro,limit=1] at @s run particle minecraft:flash ~ ~1.4 ~ 0 0 0 0 1 force
execute as @e[tag=eco_jefe_intro,limit=1] at @s run playsound minecraft:entity.zombie_villager.converted hostile @a ~ ~ ~ 2 0.5
execute as @e[tag=eco_jefe_intro,limit=1] run effect give @s minecraft:glowing 3 0 true
