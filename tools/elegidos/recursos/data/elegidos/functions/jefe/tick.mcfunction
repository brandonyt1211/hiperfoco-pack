execute unless entity @e[type=minecraft:wither_skeleton,tag=eco_jefe] at @e[type=minecraft:marker,tag=eco_p_arena,limit=1] if entity @a[distance=..64] run function elegidos:jefe/derrotado
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] at @s run function elegidos:jefe/ia
execute as @e[type=minecraft:marker,tag=eco_marca] at @s run function elegidos:jefe/marca
