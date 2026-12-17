# Animación 8 (la lee el modelo del jefe por la parte decimal de su vida máxima) durante 100 ticks
execute if entity @s[type=!minecraft:giant] run attribute @s minecraft:generic.max_health base set 600.8
execute if entity @s[type=minecraft:giant] run attribute @s minecraft:generic.max_health base set 800.8
scoreboard players set #atq eco_t 100
