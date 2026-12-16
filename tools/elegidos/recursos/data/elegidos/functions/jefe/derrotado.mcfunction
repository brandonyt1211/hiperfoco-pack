scoreboard players set #jefe eco_var 0
scoreboard players reset #dijo eco_var
bossbar set elegidos:jefe visible false
execute unless entity @e[type=minecraft:giant,tag=eco_vencido] at @e[type=minecraft:marker,tag=eco_jefe_pos,limit=1] run function elegidos:anim/muerte
kill @e[type=minecraft:marker,tag=eco_jefe_pos]
execute as @e[type=minecraft:illusioner,tag=eco_espejo] at @s run function elegidos:anim/temp_fin
execute as @e[type=minecraft:illusioner,tag=eco_ilusion] at @s run function elegidos:anim/temp_fin
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
tag @a remove eco_lider
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run tag @p[distance=..64] add eco_lider
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run effect give @a[distance=..64] minecraft:resistance 20 4 true
execute unless entity @e[type=minecraft:giant,tag=eco_vencido] run schedule function elegidos:jefe/victoria 2s
execute if entity @e[type=minecraft:giant,tag=eco_vencido] run schedule function elegidos:jefe/victoria 16s
