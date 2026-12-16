data merge entity @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] {NoAI:0b}
scoreboard players set #jefe eco_var 2
execute at @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] run effect give @a[distance=..40] minecraft:darkness 3 0 true
execute at @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] run title @a[distance=..64] actionbar {"text":"Cuidado: no todo lo que ven es real","color":"aqua","bold":true}
