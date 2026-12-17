# Se ejecuta como el jefe (esqueleto en fase 1, gigante después), en su posición, cada tick
tp @e[type=minecraft:marker,tag=eco_jefe_pos,limit=1] ~ ~ ~
execute store result score #hp eco_var run data get entity @s Health 1
execute store result bossbar elegidos:jefe value run scoreboard players get #hp eco_var
bossbar set elegidos:jefe players @a[distance=..64]
execute if score #fase eco_var matches 3 if score #hp eco_var matches 250..400 unless score #dijo3 eco_var matches 1.. run function elegidos:jefe/dialogo_fase3
execute if score #fase eco_var matches 1 if score #hp eco_var matches 150..220 unless score #dijo eco_var matches 1.. run function elegidos:jefe/dialogo_medio
execute if entity @s[type=minecraft:wither_skeleton] run particle minecraft:dust 1 0 0.86 0.8 ~ ~1.3 ~ 0.25 0.6 0.25 0 2 normal
execute if entity @s[type=minecraft:iron_golem] run particle minecraft:dust 1 0 0.86 1.2 ~ ~1.6 ~ 0.5 0.9 0.5 0 4 normal
execute if entity @s[type=minecraft:iron_golem] run particle minecraft:dust 0.3 0.9 1 1 ~ ~1.6 ~ 0.5 0.9 0.5 0 2 normal
execute if entity @s[type=minecraft:giant] run particle minecraft:dust 1 0 0.86 2.5 ~ ~6 ~ 1.4 5 1.4 0 10 normal
execute if entity @s[type=minecraft:giant] run particle minecraft:dust 0 0 0 2 ~ ~6 ~ 1.4 5 1.4 0 6 normal
execute if score #atq eco_t matches 1 run function elegidos:ataque/fin
execute if score #atq eco_t matches 1.. run scoreboard players remove #atq eco_t 1
scoreboard players add #pulso eco_t 1
scoreboard players add #salto eco_t 1
scoreboard players add #ecos eco_t 1
execute if score #pulso eco_t >= #paviso eco_var run function elegidos:jefe/pulso_aviso
execute if score #pulso eco_t >= #pmax eco_var run function elegidos:jefe/pulso
execute if entity @s[type=minecraft:wither_skeleton] if score #salto eco_t matches 200.. run function elegidos:jefe/salto
execute unless score #fase eco_var matches 2 if score #ecos eco_t matches 300.. run function elegidos:jefe/ecos
execute if score #fase eco_var matches 2.. run scoreboard players add #lluvia eco_t 1
execute if score #fase eco_var matches 2.. if score #lluvia eco_t matches 80.. run function elegidos:jefe/lluvia
execute if entity @s[type=minecraft:giant] run function elegidos:jefe/gigante
execute if entity @s[type=minecraft:iron_golem] run function elegidos:jefe/golem
