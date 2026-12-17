# Se acabó la vida de esta fase (se ejecuta como el jefe): se queda quieto, se dobla entre glitches,
# la barra se vacía y, tras unos segundos, se transforma en la fase siguiente.
scoreboard players set #jefe eco_var 3
tag @s add eco_cayendo
scoreboard players operation #drena eco_var = #vida eco_var
data merge entity @s {NoAI:1b,Invulnerable:1b,Motion:[0.0d,0.0d,0.0d]}
function elegidos:ataque/c8
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
effect give @a[distance=..64] minecraft:resistance 12 4 true
title @a[distance=..64] times 5 50 15
execute if score #fase eco_var matches 1 run title @a[distance=..64] subtitle {"text":"...pero el Eco no se rinde","color":"gray","italic":true}
execute if score #fase eco_var matches 1 run title @a[distance=..64] title {"text":"FASE 1 SUPERADA","color":"light_purple","bold":true}
execute if score #fase eco_var matches 2 run title @a[distance=..64] subtitle {"text":"...algo más grande despierta","color":"gray","italic":true}
execute if score #fase eco_var matches 2 run title @a[distance=..64] title {"text":"FASE 2 SUPERADA","color":"aqua","bold":true}
playsound minecraft:entity.wither.hurt hostile @a ~ ~ ~ 2 0.5
playsound minecraft:block.glass.break hostile @a ~ ~ ~ 2 0.5
playsound minecraft:block.beacon.deactivate hostile @a ~ ~ ~ 2 0.7
particle minecraft:flash ~ ~1.2 ~ 0 0 0 0 1 force
particle minecraft:dust 1 0 0.86 2 ~ ~1.2 ~ 0.6 0.9 0.6 0 120 force
particle minecraft:dust 0 0 0 2 ~ ~1.2 ~ 0.6 0.9 0.6 0 80 force
scoreboard players set #caer_t eco_t 0
function elegidos:fase/drenar
schedule function elegidos:fase/espasmo 6t
schedule function elegidos:fase/voz 25t
schedule function elegidos:fase/transformar 95t
