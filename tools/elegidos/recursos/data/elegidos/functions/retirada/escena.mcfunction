# (como el titán arrodillado) Reúne a los jugadores delante de él, mirándolo, y empieza la cinemática «¡Volveré!»
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
summon minecraft:armor_stand ~ ~2.05 ~ {Tags:["eco_ancla_f2"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
tp @e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1] ~ ~2.05 ~ ~ 0
execute positioned ^ ^ ^15 run spreadplayers ~ ~ 1 5 false @a[distance=..90]
summon minecraft:marker ~ ~6 ~ {Tags:["eco_mirar"]}
execute as @a[distance=..90] at @s run tp @s ~ ~ ~ facing entity @e[type=minecraft:marker,tag=eco_mirar,limit=1] feet
kill @e[type=minecraft:marker,tag=eco_mirar]
effect give @a[distance=..90] minecraft:resistance 25 4 true
icinematics play elegidos/jefe_retirada @a[distance=..90]
