# Convierte puntos antiguos (marker, invisibles para la cámara) en soportes invisibles
execute as @e[type=minecraft:marker,tag=eco_p_santuario,limit=1] at @s run summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_punto","eco_p_santuario"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,DisabledSlots:4144959}
execute as @e[type=minecraft:marker,tag=eco_p_santuario,limit=1] at @s run tp @e[type=minecraft:armor_stand,tag=eco_p_santuario,limit=1] ~ ~ ~ ~ 0
kill @e[type=minecraft:marker,tag=eco_p_santuario]
execute as @e[type=minecraft:marker,tag=eco_p_arena,limit=1] at @s run summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_punto","eco_p_arena"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,DisabledSlots:4144959}
execute as @e[type=minecraft:marker,tag=eco_p_arena,limit=1] at @s run tp @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] ~ ~ ~ ~ 0
kill @e[type=minecraft:marker,tag=eco_p_arena]
