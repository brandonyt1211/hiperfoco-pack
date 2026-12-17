# No se quema al sol mientras espera
data merge entity @s {Fire:0s}
execute if predicate elegidos:azar_05 run tp @s ~ ~ ~ ~50 ~
execute if predicate elegidos:azar_05 run tp @s ~ ~ ~ ~-70 ~
execute if predicate elegidos:azar_02 run playsound minecraft:entity.zombie.ambient hostile @a ~ ~ ~ 0.8 1.6
