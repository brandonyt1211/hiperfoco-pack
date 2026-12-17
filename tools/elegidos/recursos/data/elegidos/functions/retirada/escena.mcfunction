# (como el titán arrodillado) Reúne a los jugadores delante de él, mirándolo, y empieza la cinemática «¡Volveré!»
tag @a remove eco_ve
execute unless score #prueba eco_var matches 1 run tag @a[distance=..90] add eco_ve
execute if score #prueba eco_var matches 1 run tag @a[tag=eco_probador] add eco_ve
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
summon minecraft:armor_stand ~ ~2.05 ~ {Tags:["eco_ancla_f2"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
tp @e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1] ~ ~2.05 ~ ~ 0
execute positioned ^ ^ ^15 run spreadplayers ~ ~ 1 5 false @a[tag=eco_ve]
summon minecraft:marker ~ ~6 ~ {Tags:["eco_mirar"]}
execute as @a[tag=eco_ve] at @s run tp @s ~ ~ ~ facing entity @e[type=minecraft:marker,tag=eco_mirar,limit=1] feet
kill @e[type=minecraft:marker,tag=eco_mirar]
effect give @a[tag=eco_ve] minecraft:resistance 25 4 true
icinematics play elegidos/jefe_retirada @a[tag=eco_ve]
