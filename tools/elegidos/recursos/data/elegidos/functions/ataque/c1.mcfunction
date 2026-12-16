# Animación de ataque 1 (la lee el modelo del jefe): vida máxima 600.1 durante 25 ticks
execute if entity @s[tag=eco_jefe] run attribute @s minecraft:generic.max_health base set 600.1
execute if entity @s[tag=eco_jefe] run scoreboard players set #atq eco_t 25
