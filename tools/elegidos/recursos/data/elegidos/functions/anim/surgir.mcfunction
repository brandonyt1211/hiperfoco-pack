# Sube a la entidad desde el subsuelo (2,6 bloques en 50 ticks) rompiendo la tierra
tp @s ~ ~0.052 ~
particle minecraft:block minecraft:dirt ~ ~0.2 ~ 0.7 0.1 0.7 0 5 force
particle minecraft:block minecraft:stone ~ ~0.2 ~ 0.7 0.1 0.7 0 3 force
particle minecraft:dust 1 0 0.86 1.2 ~ ~0.6 ~ 0.4 0.5 0.4 0 2 force
execute if score @s eco_t matches 50 run playsound minecraft:entity.warden.dig hostile @a ~ ~ ~ 2 0.7
execute if score @s eco_t matches 25 run playsound minecraft:block.gravel.break hostile @a ~ ~ ~ 2 0.5
scoreboard players remove @s eco_t 1
execute if score @s eco_t matches ..0 run function elegidos:anim/surgir_fin
