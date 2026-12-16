# Animación de ataque 4 (la lee el modelo del jefe): vida máxima 600.4 durante 30 ticks
execute if entity @s[tag=eco_jefe] run attribute @s minecraft:generic.max_health base set 600.4
execute if entity @s[tag=eco_jefe] run scoreboard players set #atq eco_t 30
