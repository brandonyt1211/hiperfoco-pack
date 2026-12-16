execute as @e[type=minecraft:giant,tag=eco_jefe,tag=eco_surge] at @s run function elegidos:anim/surgir_fin
data merge entity @e[type=minecraft:giant,tag=eco_jefe,limit=1] {Invulnerable:0b,NoGravity:0b}
scoreboard players set #jefe eco_var 2
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run effect give @a[distance=..40] minecraft:darkness 3 0 true
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run title @a[distance=..64] actionbar {"text":"Cuidado: no todo lo que ven es real","color":"aqua","bold":true}
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Ahora sí. Mírenme bien.","color":"white","italic":true,"bold":false}]
