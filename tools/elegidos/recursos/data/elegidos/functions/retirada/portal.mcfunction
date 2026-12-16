# Se abre un portal del Eco detrás de él: marco de obsidiana llorona y superficie de portal que crecen desde el centro.
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s rotated ~ 0 positioned ^ ^2.05 ^-7 run summon minecraft:block_display ~ ~ ~ {Tags:["eco_portal","eco_portal_marco","eco_portal_nuevo"],block_state:{Name:"minecraft:crying_obsidian"},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,8f,0f],scale:[0.01f,0.01f,0.01f]}}
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s rotated ~ 0 positioned ^ ^2.05 ^-6.8 run summon minecraft:block_display ~ ~ ~ {Tags:["eco_portal","eco_portal_cara","eco_portal_nuevo"],block_state:{Name:"minecraft:nether_portal",Properties:{axis:"x"}},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,8f,0f],scale:[0.01f,0.01f,0.01f]}}
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run tp @e[type=minecraft:block_display,tag=eco_portal_nuevo] ~ ~ ~ ~ 0
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s rotated ~ 0 run tp @e[type=minecraft:block_display,tag=eco_portal_marco,tag=eco_portal_nuevo] ^ ^2.05 ^-7 ~ 0
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s rotated ~ 0 run tp @e[type=minecraft:block_display,tag=eco_portal_cara,tag=eco_portal_nuevo] ^ ^2.05 ^-6.8 ~ 0
execute as @e[type=minecraft:giant,tag=eco_vencido,tag=eco_prueba_obj] run tag @e[type=minecraft:block_display,tag=eco_portal_nuevo] add eco_prueba_obj
tag @e[tag=eco_portal_nuevo] remove eco_portal_nuevo
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:block.end_portal.spawn hostile @a[distance=..80] ~ ~ ~ 2 0.6
execute as @e[type=minecraft:giant,tag=eco_vencido] at @s run playsound minecraft:block.portal.trigger hostile @a[distance=..80] ~ ~ ~ 2 0.7
schedule function elegidos:retirada/portal_abrir 2t
