# Animación de ataque 6 (la lee el modelo del jefe): vida máxima 600.6 durante 24 ticks
execute if entity @s[tag=eco_jefe] run attribute @s minecraft:generic.max_health base set 600.6
execute if entity @s[tag=eco_jefe] run scoreboard players set #atq eco_t 24
