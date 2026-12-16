execute unless entity @e[type=minecraft:marker,tag=eco_p_santuario] run tellraw @s {"text":"[Elegidos] Primero marca el Santuario: párate ahí y usa /function elegidos:puntos/santuario","color":"red"}
execute if entity @e[type=minecraft:marker,tag=eco_p_santuario] run function elegidos:evento/despertar_1
