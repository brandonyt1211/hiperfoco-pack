# Pisotón: onda de tierra que golpea y lanza a 6 bloques
scoreboard players set #pisoton eco_t 0
particle minecraft:explosion ~ ~0.3 ~ 3 0.1 3 0 10 force
particle minecraft:block minecraft:stone ~ ~0.2 ~ 4 0.1 4 0 120 force
particle minecraft:dust 1 0 0.86 2 ~ ~0.3 ~ 4 0.1 4 0 60 force
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 2 0.5
playsound minecraft:entity.ravager.roar hostile @a ~ ~ ~ 2 0.6
execute if score #fase eco_var matches 2 as @a[distance=..6,gamemode=!spectator,gamemode=!creative] run damage @s 9 minecraft:magic
execute if score #fase eco_var matches 3.. as @a[distance=..6,gamemode=!spectator,gamemode=!creative] run damage @s 12 minecraft:magic
effect give @a[distance=..6,gamemode=!spectator,gamemode=!creative] minecraft:levitation 1 2 true
execute if predicate elegidos:azar_05 run tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Aplastarlos no es nada personal.","color":"white","italic":true,"bold":false}]
