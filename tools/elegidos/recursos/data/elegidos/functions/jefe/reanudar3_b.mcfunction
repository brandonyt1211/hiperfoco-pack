execute unless score #prueba eco_var matches 1 run scoreboard players set #jefe eco_var 2
execute if score #prueba eco_var matches 1 run schedule function elegidos:prueba/limpiar 3s
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run effect give @a[distance=..40] minecraft:darkness 3 0 true
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run title @a[distance=..64] actionbar {"text":"Cuidado: no todo lo que ven es real","color":"aqua","bold":true}
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run function elegidos:voz/h15
