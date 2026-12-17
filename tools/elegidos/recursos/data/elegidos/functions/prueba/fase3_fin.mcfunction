execute as @e[tag=eco_jefe_prueba,tag=eco_surge] at @s run function elegidos:anim/surgir_fin
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
execute at @e[type=minecraft:giant,tag=eco_jefe_prueba,limit=1] run title @a[distance=..64] times 5 50 15
execute at @e[type=minecraft:giant,tag=eco_jefe_prueba,limit=1] run title @a[distance=..64] subtitle {"text":"Volvió con el doble de vida","color":"yellow"}
execute at @e[type=minecraft:giant,tag=eco_jefe_prueba,limit=1] run title @a[distance=..64] title {"text":"¡VIDA DOBLE!","color":"dark_red","bold":true}
