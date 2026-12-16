# Lluvia de textura (fase 2+): marca el suelo bajo cada jugador; 1,5 s después golpea ahí
scoreboard players set #lluvia eco_t 0
execute as @e[tag=eco_jefe,limit=1] run function elegidos:ataque/c5
execute at @a[distance=..30,gamemode=!spectator,gamemode=!creative] run summon minecraft:marker ~ ~ ~ {Tags:["eco_marca","eco_nueva"]}
scoreboard players set @e[type=minecraft:marker,tag=eco_nueva] eco_t 30
tag @e[type=minecraft:marker,tag=eco_nueva] remove eco_nueva
