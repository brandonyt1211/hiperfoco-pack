# Levanta la pierna antes del pisotón: aviso para esquivar
scoreboard players set #pcarga eco_t 14
scoreboard players set #pisoton eco_t 0
function elegidos:ataque/c6
particle minecraft:dust 1 0 0.86 2 ~ ~0.2 ~ 3 0 3 0 30 force
playsound minecraft:entity.ravager.stunned hostile @a ~ ~ ~ 2 0.5
