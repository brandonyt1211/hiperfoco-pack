# Fase 2 (Heraldo Quebrado, alto de un gólem): camina hacia el más cercano y golpea cuerpo a cuerpo
scoreboard players add #paso eco_t 1
scoreboard players add #golpe eco_t 1
execute if entity @a[distance=..3,gamemode=!spectator,gamemode=!creative] facing entity @p[gamemode=!spectator,gamemode=!creative] feet rotated ~ 0 run tp @s ~ ~ ~ ~ ~
execute unless entity @a[distance=..2.6,gamemode=!spectator,gamemode=!creative] if entity @a[distance=..40,gamemode=!spectator,gamemode=!creative] run function elegidos:jefe/golem_caminar
execute if block ~ ~-0.3 ~ #elegidos:pasable run tp @s ~ ~-0.3 ~
execute if score #gcarga eco_t matches 1 run function elegidos:jefe/golpe
execute if score #gcarga eco_t matches 1.. run scoreboard players remove #gcarga eco_t 1
execute unless score #gcarga eco_t matches 1.. if score #golpe eco_t matches 30.. if entity @a[distance=..3.2,gamemode=!spectator,gamemode=!creative] run function elegidos:jefe/golpe_carga
