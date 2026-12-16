# El grito final: título grande y temblor
title @a times 0 50 15
title @a subtitle ""
title @a title {"text":"¡VOLVERÉ!","color":"dark_purple","bold":true}
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:sonic_boom ~ ~6 ~ 1 1 1 0 3 force
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:entity.warden.roar hostile @a[distance=..80] ~ ~ ~ 1 0.5
