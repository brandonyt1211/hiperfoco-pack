# Aviso de 1 segundo antes del Pulso del Eco: anillo magenta en el suelo
particle minecraft:dust 1 0 0.86 2 ~ ~0.2 ~ 3.5 0 3.5 0 25 force
execute if score #pulso eco_t = #paviso eco_var run function elegidos:ataque/c1
execute if score #pulso eco_t = #paviso eco_var run playsound minecraft:entity.warden.sonic_charge hostile @a ~ ~ ~ 2 0.8
