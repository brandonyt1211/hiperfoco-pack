function elegidos:ataque/c2
execute positioned ^ ^ ^1.6 as @a[distance=..2.4,gamemode=!spectator,gamemode=!creative] run damage @s 10 minecraft:mob_attack
execute positioned ^ ^ ^1.6 run effect give @a[distance=..2.4,gamemode=!spectator,gamemode=!creative] minecraft:levitation 1 2 true
execute positioned ^ ^ ^1.6 run particle minecraft:explosion ~ ~0.4 ~ 0.6 0.1 0.6 0 3 force
execute positioned ^ ^ ^1.6 run particle minecraft:dust 1 0 0.86 2 ~ ~0.3 ~ 1 0.1 1 0 30 force
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 1.2 1.3
playsound minecraft:block.anvil.land hostile @a ~ ~ ~ 1 0.6
