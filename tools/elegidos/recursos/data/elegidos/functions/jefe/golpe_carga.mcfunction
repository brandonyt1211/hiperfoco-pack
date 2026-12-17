# Alza los dos puños (animación de carga) y golpea 8 ticks después
scoreboard players set #gcarga eco_t 8
scoreboard players set #golpe eco_t 0
function elegidos:ataque/c1
scoreboard players set #atq eco_t 9
playsound minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 1.4 0.6
