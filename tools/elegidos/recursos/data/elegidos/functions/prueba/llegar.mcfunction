# Solo para probar: te lleva al centro de la arena (si el aviso ya se dio, el jefe despierta al llegar)
execute unless entity @e[type=minecraft:armor_stand,tag=eco_p_arena] run tellraw @s {"text":"[Elegidos] Primero marca la arena: /function elegidos:puntos/arena","color":"red"}
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run tp @s ~ ~ ~
