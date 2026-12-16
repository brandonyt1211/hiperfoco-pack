scoreboard players set #fase eco_var 3
scoreboard players set #pmax eco_var 60
scoreboard players set #paviso eco_var 42
scoreboard players set #pulso eco_t 0
attribute @s minecraft:generic.movement_speed base set 0.4
effect give @s minecraft:strength 9999 0 true
effect give @s minecraft:glowing 9999 0 true
title @a[distance=..64] times 5 40 10
title @a[distance=..64] subtitle {"text":"No los dejará ir","color":"red"}
title @a[distance=..64] title {"text":"Fase final","color":"dark_red","bold":true}
playsound minecraft:entity.warden.roar hostile @a ~ ~ ~ 2 0.8
bossbar set elegidos:jefe color red
