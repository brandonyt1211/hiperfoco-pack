# Entidades temporales (suelo roto, ilusiones, sombras, caleidoscopio)
scoreboard players remove @s eco_vida 1
execute if entity @s[type=minecraft:block_display,tag=eco_losa,scores={eco_vida=158}] run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{translation:[-0.5f,-0.2f,-0.5f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_escombro,scores={eco_vida=158}] run data merge entity @s {start_interpolation:0,interpolation_duration:6,transformation:{translation:[-0.2f,1.8f,-0.2f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_escombro,scores={eco_vida=151}] run data merge entity @s {start_interpolation:0,interpolation_duration:9,transformation:{translation:[-0.2f,-0.7f,-0.2f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_kaleido,scores={eco_vida=78}] run function elegidos:anim/kaleido_abrir
execute if entity @s[type=minecraft:block_display,tag=eco_kaleido,scores={eco_vida=16}] run data merge entity @s {start_interpolation:0,interpolation_duration:15,transformation:{scale:[0f,0f,0f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_losa,scores={eco_vida=20}] run data merge entity @s {start_interpolation:0,interpolation_duration:19,transformation:{translation:[-0.5f,-1.2f,-0.5f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_hoyo,scores={eco_vida=20}] run data merge entity @s {start_interpolation:0,interpolation_duration:19,transformation:{scale:[0f,1f,0f],translation:[0f,0f,0f]}}
execute if entity @s[type=minecraft:item_display,tag=eco_cubo_error,scores={eco_vida=198}] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[0.55f,0.55f,0.55f],left_rotation:[0.2778f,0.3650f,0.1151f,0.8811f]}}
execute if entity @s[type=minecraft:item_display,tag=eco_cubo_error,scores={eco_vida=176}] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{left_rotation:[0.2663f,0.8478f,0.3370f,0.3112f]}}
execute if entity @s[type=minecraft:item_display,tag=eco_cubo_error,scores={eco_vida=136}] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{left_rotation:[-0.2663f,0.8478f,0.3370f,-0.3112f]}}
execute if entity @s[type=minecraft:item_display,tag=eco_esquirla,scores={eco_vida=38}] run function elegidos:anim/esquirla_volar
execute if entity @s[type=minecraft:item_display,tag=eco_esquirla,scores={eco_vida=14}] run data merge entity @s {start_interpolation:0,interpolation_duration:13,transformation:{scale:[0f,0f,0f]}}
execute if score @s eco_vida matches ..0 run function elegidos:anim/temp_fin
