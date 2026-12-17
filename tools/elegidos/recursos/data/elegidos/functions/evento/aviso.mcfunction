# Úsalo en el pueblo central (spawn): Kenji anuncia la amenaza, marca el lugar en el mapa de todos
# y deja la arena «armada»: el jefe aparece solo cuando alguien llega al centro.
# El lugar es el punto de arena: ponte donde quieras (la montaña) y usa /function elegidos:puntos/arena
execute unless entity @e[type=minecraft:armor_stand,tag=eco_p_arena] run tellraw @s {"text":"[Elegidos] Primero marca el lugar del jefe: ve allí y usa /function elegidos:puntos/arena","color":"red"}
execute if entity @e[type=minecraft:armor_stand,tag=eco_p_arena] if score #jefe eco_var matches 1.. run tellraw @s {"text":"[Elegidos] El jefe ya está activo. Para cancelarlo: /function elegidos:evento/cancelar","color":"red"}
execute if entity @e[type=minecraft:armor_stand,tag=eco_p_arena] unless score #jefe eco_var matches 1.. run tag @a remove eco_kenji
execute if entity @e[type=minecraft:armor_stand,tag=eco_p_arena] unless score #jefe eco_var matches 1.. run tag @s add eco_kenji
execute if entity @e[type=minecraft:armor_stand,tag=eco_p_arena] unless score #jefe eco_var matches 1.. run function elegidos:amenaza/iniciar

