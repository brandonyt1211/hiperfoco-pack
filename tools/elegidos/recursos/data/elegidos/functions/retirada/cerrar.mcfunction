# Cruza el portal y este se cierra
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run particle minecraft:flash ~ ~6 ~ 0 0 0 0 1 force
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:entity.enderman.teleport hostile @a[distance=..80] ~ ~ ~ 3 0.5
tp @e[type=minecraft:giant,tag=eco_vencido] ~ -400 ~
kill @e[type=minecraft:giant,tag=eco_vencido]
data merge entity @e[type=minecraft:block_display,tag=eco_portal_marco,limit=1] {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,8f,0f],scale:[0.01f,0.01f,0.01f]}}
data merge entity @e[type=minecraft:block_display,tag=eco_portal_cara,limit=1] {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,8f,0f],scale:[0.01f,0.01f,0.01f]}}
execute as @e[type=minecraft:block_display,tag=eco_portal_cara] at @s run playsound minecraft:block.beacon.deactivate hostile @a[distance=..80] ~ ~ ~ 3 0.5
schedule function elegidos:retirada/borrar 22t
