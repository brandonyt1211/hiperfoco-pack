# (sigue fase/caer, ya mirando a los jugadores)
tp @s ~ ~ ~ ~ 0
tag @a remove eco_ve
execute unless score #prueba eco_var matches 1 run tag @a[distance=..90] add eco_ve
execute if score #prueba eco_var matches 1 run tag @a[tag=eco_probador] add eco_ve
function elegidos:fase2/preparar
tag @s add eco_cayendo
function elegidos:ataque/c8
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
# los jugadores quedan reunidos delante, mirándolo (más lejos antes del titán)
execute if score #fase eco_var matches 1 positioned ^ ^ ^9 run spreadplayers ~ ~ 1 4 false @a[tag=eco_ve]
execute if score #fase eco_var matches 2 positioned ^ ^ ^14 run spreadplayers ~ ~ 1 5 false @a[tag=eco_ve]
execute as @a[tag=eco_ve] at @s run tp @s ~ ~ ~ facing entity @e[tag=eco_cayendo,limit=1] feet
effect give @a[tag=eco_ve] minecraft:resistance 30 4 true
execute if score #fase eco_var matches 1 run icinematics play elegidos/jefe_fase2 @a[tag=eco_ve]
execute if score #fase eco_var matches 2 run icinematics play elegidos/jefe_fase3 @a[tag=eco_ve]
playsound minecraft:block.glass.break hostile @a ~ ~ ~ 2 0.5
particle minecraft:flash ~ ~1.2 ~ 0 0 0 0 1 force
particle minecraft:dust 1 0 0.86 2 ~ ~1.2 ~ 0.6 0.9 0.6 0 120 force
particle minecraft:dust 0 0 0 2 ~ ~1.2 ~ 0.6 0.9 0.6 0 80 force
scoreboard players set #caer_t eco_t 0
function elegidos:fase/drenar
schedule function elegidos:fase/espasmo 6t
schedule function elegidos:fase/transformar 100t
