scoreboard players add #paso eco_t 1
scoreboard players add #pisoton eco_t 1
execute if entity @a[distance=..5,gamemode=!spectator,gamemode=!creative] facing entity @p[gamemode=!spectator,gamemode=!creative] feet rotated ~ 0 run tp @s ~ ~ ~ ~ ~
execute unless entity @a[distance=..5,gamemode=!spectator,gamemode=!creative] if entity @a[distance=..48,gamemode=!spectator,gamemode=!creative] run function elegidos:jefe/gigante_caminar
execute if block ~ ~-0.3 ~ #elegidos:pasable run tp @s ~ ~-0.3 ~
execute if score #pcarga eco_t matches 1 run function elegidos:jefe/pisoton
execute if score #pcarga eco_t matches 1.. run scoreboard players remove #pcarga eco_t 1
execute unless score #pcarga eco_t matches 1.. if score #pisoton eco_t >= #pisomax eco_var if entity @a[distance=..7,gamemode=!spectator,gamemode=!creative] run function elegidos:jefe/pisoton_carga
