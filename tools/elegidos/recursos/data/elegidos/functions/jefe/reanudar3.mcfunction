# Empieza la fase 3: el titán termina de subir y vuelve con el DOBLE de vida
execute as @e[type=minecraft:giant,tag=eco_jefe,tag=eco_surge] at @s run function elegidos:anim/surgir_fin
data merge entity @e[type=minecraft:giant,tag=eco_jefe,limit=1] {Invulnerable:0b,NoGravity:0b}
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
bossbar set elegidos:jefe name {"text":"Heraldo del Eco, Despierto  ×2","color":"dark_red","bold":true}
scoreboard players set #lmax eco_var 800
function elegidos:fase/llenar_inicio
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run title @a[distance=..64] times 5 50 15
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run title @a[distance=..64] subtitle {"text":"Volvió con el doble de vida","color":"yellow"}
execute at @e[type=minecraft:giant,tag=eco_jefe,limit=1] run title @a[distance=..64] title {"text":"¡VIDA DOBLE!","color":"dark_red","bold":true}
schedule function elegidos:jefe/reanudar3_b 60t
