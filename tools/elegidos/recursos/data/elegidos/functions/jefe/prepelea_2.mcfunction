execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run function elegidos:voz/h16
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe] at @s run particle minecraft:dust 0.7 0 1 1.5 ~ ~1 ~ 0.6 1 0.6 0 60 force
schedule function elegidos:jefe/prepelea_3 70t
