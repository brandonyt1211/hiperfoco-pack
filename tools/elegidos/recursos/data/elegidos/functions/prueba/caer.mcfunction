# Animación de fase vencida sobre el jefe de prueba (sin barra ni combate)
tag @s add eco_cayendo
data merge entity @s {NoAI:1b,Invulnerable:1b}
function elegidos:ataque/c8
title @a[distance=..64] times 5 50 15
execute if entity @s[type=minecraft:wither_skeleton] run title @a[distance=..64] subtitle {"text":"...pero el Eco no se rinde","color":"gray","italic":true}
execute if entity @s[type=minecraft:wither_skeleton] run title @a[distance=..64] title {"text":"FASE 1 SUPERADA","color":"light_purple","bold":true}
execute if entity @s[type=minecraft:iron_golem] run title @a[distance=..64] subtitle {"text":"...algo más grande despierta","color":"gray","italic":true}
execute if entity @s[type=minecraft:iron_golem] run title @a[distance=..64] title {"text":"FASE 2 SUPERADA","color":"aqua","bold":true}
playsound minecraft:entity.wither.hurt hostile @a ~ ~ ~ 2 0.5
playsound minecraft:block.glass.break hostile @a ~ ~ ~ 2 0.5
playsound minecraft:block.beacon.deactivate hostile @a ~ ~ ~ 2 0.7
particle minecraft:flash ~ ~1.2 ~ 0 0 0 0 1 force
particle minecraft:dust 1 0 0.86 2 ~ ~1.2 ~ 0.6 0.9 0.6 0 120 force
scoreboard players set #caer_t eco_t 0
schedule function elegidos:fase/espasmo 6t
schedule function elegidos:prueba/caer_voz 25t
