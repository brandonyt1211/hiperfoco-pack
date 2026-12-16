kill @e[type=minecraft:marker,tag=eco_p_santuario]
kill @e[type=minecraft:armor_stand,tag=eco_p_santuario]
summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_punto","eco_p_santuario"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,DisabledSlots:4144959}
tp @e[type=minecraft:armor_stand,tag=eco_p_santuario,limit=1] ~ ~ ~ ~ 0
forceload add ~ ~
particle minecraft:end_rod ~ ~1 ~ 0.3 1 0.3 0.02 60 force
tellraw @s [{"text":"[Elegidos] ","color":"light_purple"},{"text":"Santuario marcado aquí. Las cámaras miran hacia donde estabas mirando.","color":"white"}]
