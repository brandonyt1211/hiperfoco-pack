# Se ejecuta como el jefe, en su posición, cada tick
tp @e[type=minecraft:marker,tag=eco_jefe_pos,limit=1] ~ ~ ~
execute store result score #hp eco_var run data get entity @s Health 1
execute store result bossbar elegidos:jefe value run scoreboard players get #hp eco_var
bossbar set elegidos:jefe players @a[distance=..64]
execute if score #fase eco_var matches 1 if score #hp eco_var matches ..300 run function elegidos:jefe/fase2
execute if score #fase eco_var matches 2 if score #hp eco_var matches ..120 run function elegidos:jefe/fase3
particle minecraft:dust 1 0 0.86 1.2 ~ ~1.3 ~ 0.3 0.7 0.3 0 4 normal
particle minecraft:portal ~ ~1 ~ 0.4 0.8 0.4 0.4 3 normal
scoreboard players add #pulso eco_t 1
scoreboard players add #salto eco_t 1
scoreboard players add #ecos eco_t 1
execute if score #pulso eco_t >= #paviso eco_var run function elegidos:jefe/pulso_aviso
execute if score #pulso eco_t >= #pmax eco_var run function elegidos:jefe/pulso
execute if score #salto eco_t matches 200.. run function elegidos:jefe/salto
execute if score #ecos eco_t matches 300.. run function elegidos:jefe/ecos
execute if score #fase eco_var matches 2.. run scoreboard players add #lluvia eco_t 1
execute if score #fase eco_var matches 2.. if score #lluvia eco_t matches 80.. run function elegidos:jefe/lluvia
