execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run icinematics play elegidos/jefe_aparicion @a[distance=..64]
execute unless entity @e[type=minecraft:zombie,tag=eco_pollo] at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run function elegidos:intro/pollo
tag @e[tag=eco_nuevo_pollo] remove eco_nuevo_pollo
schedule function elegidos:intro/temblor 14s
schedule function elegidos:jefe/invocar 20s
schedule function elegidos:intro/agarrar 23s
schedule function elegidos:intro/convertir 26s
schedule function elegidos:intro/absorber 30s
schedule function elegidos:jefe/prepelea 47s
