# Mientras la amenaza no despierte: rayo de luz visible de lejos y distancia en pantalla
scoreboard players add #aviso_t eco_t 1
execute if score #aviso_t eco_t matches 10.. at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run function elegidos:amenaza/rayo
execute if score #aviso_t eco_t matches 10.. as @a[gamemode=!spectator] run function elegidos:amenaza/distancia
execute if score #aviso_t eco_t matches 10.. run scoreboard players set #aviso_t eco_t 0
