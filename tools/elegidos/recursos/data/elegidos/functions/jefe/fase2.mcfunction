scoreboard players set #fase eco_var 2
scoreboard players set #pmax eco_var 90
scoreboard players set #paviso eco_var 70
scoreboard players set #pulso eco_t 0
attribute @s minecraft:generic.movement_speed base set 0.36
effect give @a[distance=..40] minecraft:darkness 4 0 true
title @a[distance=..64] times 5 40 10
title @a[distance=..64] subtitle {"text":"El Eco despierta","color":"light_purple"}
title @a[distance=..64] title {"text":"Fase 2","color":"dark_purple","bold":true}
playsound minecraft:entity.wither.spawn hostile @a ~ ~ ~ 2 1.2
bossbar set elegidos:jefe color pink
