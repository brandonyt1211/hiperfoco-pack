execute facing entity @p[gamemode=!spectator,gamemode=!creative] feet rotated ~ 0 run tp @s ^ ^ ^0.14 ~ ~
execute at @s unless block ~ ~0.3 ~ #elegidos:pasable if block ~ ~1.3 ~ #elegidos:pasable run tp @s ~ ~1 ~
execute if score #paso eco_t matches 12.. run playsound minecraft:entity.iron_golem.step hostile @a ~ ~ ~ 1 0.6
execute if score #paso eco_t matches 12.. run scoreboard players set #paso eco_t 0
