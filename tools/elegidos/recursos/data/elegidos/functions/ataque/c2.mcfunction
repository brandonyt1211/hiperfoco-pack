# Animación de ataque 2 (la lee el modelo del jefe): vida máxima 600.2 durante 16 ticks
execute if entity @s[tag=eco_jefe] run attribute @s minecraft:generic.max_health base set 600.2
execute if entity @s[tag=eco_jefe] run scoreboard players set #atq eco_t 16
