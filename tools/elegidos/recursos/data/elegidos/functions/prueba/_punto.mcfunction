# Punto de prueba donde está quien prueba (no toca los puntos reales)
kill @e[type=minecraft:marker,tag=eco_prueba]
kill @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba]
summon minecraft:marker ~ ~ ~ {Tags:["eco_prueba"]}
tp @e[type=minecraft:marker,tag=eco_prueba,limit=1] ~ ~ ~ ~ 0
tag @a remove eco_lider
tag @s add eco_lider
