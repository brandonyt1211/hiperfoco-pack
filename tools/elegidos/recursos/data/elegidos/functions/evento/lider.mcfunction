# Quien activa el evento dirige los efectos que deben ocurrir una sola vez
tag @a remove eco_lider
tag @s[type=minecraft:player] add eco_lider
execute unless entity @a[tag=eco_lider] run tag @r add eco_lider
