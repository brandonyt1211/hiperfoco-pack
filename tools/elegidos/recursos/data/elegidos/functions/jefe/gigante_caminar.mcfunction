execute facing entity @p[gamemode=!spectator,gamemode=!creative] feet rotated ~ 0 run tp @s ^ ^ ^0.085 ~ ~
execute at @s unless block ~ ~0.3 ~ #elegidos:pasable if block ~ ~1.3 ~ #elegidos:pasable run tp @s ~ ~1 ~
execute if score #paso eco_t matches 16.. run function elegidos:jefe/gigante_paso
