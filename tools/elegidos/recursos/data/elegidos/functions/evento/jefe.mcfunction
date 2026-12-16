execute unless entity @e[type=minecraft:armor_stand,tag=eco_p_arena] run tellraw @s {"text":"[Elegidos] Primero marca la arena: /function elegidos:puntos/arena","color":"red"}
execute if score #jefe eco_var matches 1.. run tellraw @s {"text":"[Elegidos] El jefe ya está activo. Para cancelarlo: /function elegidos:jefe/cancelar","color":"red"}
execute if entity @e[type=minecraft:armor_stand,tag=eco_p_arena] unless score #jefe eco_var matches 1.. run function elegidos:evento/jefe_1
