# Animación de ataque 3 (la lee el modelo del jefe): vida máxima 600.3 durante 14 ticks
execute if entity @s[tag=eco_jefe] run attribute @s minecraft:generic.max_health base set 600.3
execute if entity @s[tag=eco_jefe] run scoreboard players set #atq eco_t 14
