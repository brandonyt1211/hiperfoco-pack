# Lo arrastra el portal: retrocede arrodillado hasta cruzarlo
scoreboard players add #portal eco_t 1
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run tp @s ^ ^ ^-0.22
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:reverse_portal ~ ~6 ~ 2 4 2 0.05 25 force
execute if score #portal eco_t matches 1 as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:block.portal.travel hostile @a[distance=..80] ~ ~ ~ 0.8 0.6
execute if score #portal eco_t matches ..40 run schedule function elegidos:retirada/retroceder 2t
execute if score #portal eco_t matches 41 run function elegidos:retirada/cerrar
