kill @e[type=minecraft:marker,tag=eco_p_arena]
kill @e[type=minecraft:armor_stand,tag=eco_p_arena]
summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_punto","eco_p_arena"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,DisabledSlots:4144959}
tp @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] ~ ~ ~ ~ 0
forceload add ~ ~
particle minecraft:dust 1 0 0.86 1.5 ~ ~1 ~ 0.3 1 0.3 0 80 force
tellraw @s [{"text":"[Elegidos] ","color":"light_purple"},{"text":"Arena marcada. Los jugadores aparecen 6 bloques detrás de este punto y el jefe sale del suelo 4 bloques delante.","color":"white"}]
