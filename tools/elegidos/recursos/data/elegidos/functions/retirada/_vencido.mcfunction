# Invoca al Heraldo arrodillado aquí, mirando hacia donde mira quien lo ejecuta
summon minecraft:giant ~ ~-2.4 ~ {Tags:["eco_vencido","eco_vencido_nuevo"],CustomName:'{"text":"Heraldo del Eco, Despierto","color":"dark_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,Health:7.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:7.0d}]}
tp @e[type=minecraft:giant,tag=eco_vencido_nuevo] ~ ~-2.4 ~ ~ 0
tag @e[type=minecraft:giant,tag=eco_vencido_nuevo] remove eco_vencido_nuevo
