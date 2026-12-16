# Partículas del portal mientras exista
execute as @e[type=minecraft:block_display,tag=eco_portal_cara] at @s run particle minecraft:portal ~ ~8.5 ~ 3.5 6 0.4 0.6 60 force
execute as @e[type=minecraft:block_display,tag=eco_portal_cara] at @s run particle minecraft:reverse_portal ~ ~8.5 ~ 4 6.5 0.3 0.02 25 force
execute as @e[type=minecraft:block_display,tag=eco_portal_cara] at @s run particle minecraft:dust 0.7 0 1 1.6 ~ ~8.5 ~ 4.5 7.5 0.2 0 20 force
execute if entity @e[type=minecraft:block_display,tag=eco_portal_cara] run schedule function elegidos:retirada/portal_brillo 2t
