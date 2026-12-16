# Se ejecuta como el esqueleto (real o de prueba)
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
summon minecraft:armor_stand ~ ~ ~ {Tags:["eco_ancla_f2"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
tp @e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1] ~ ~ ~ ~ 0
tag @s add eco_transforma
data merge entity @s {NoAI:1b,Invulnerable:1b}
