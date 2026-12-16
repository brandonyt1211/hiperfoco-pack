execute as @e[type=minecraft:giant,tag=eco_jefe,limit=1] store result score #vida eco_var run data get entity @s Health
execute if score #vida eco_var matches ..80 as @e[type=minecraft:giant,tag=eco_jefe,limit=1] at @s run function elegidos:retirada/rendirse
execute unless entity @e[tag=eco_jefe] at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] if entity @a[distance=..64] run function elegidos:jefe/derrotado
execute as @e[tag=eco_jefe,limit=1] at @s run function elegidos:jefe/ia
execute as @e[type=minecraft:illusioner,tag=eco_espejo,tag=!eco_surge] at @s run function elegidos:espejo/ia
execute as @e[type=minecraft:marker,tag=eco_marca] at @s run function elegidos:jefe/marca
