# Entidades temporales (suelo roto, ilusiones, sombras, caleidoscopio)
scoreboard players remove @s eco_vida 1
execute if entity @s[type=minecraft:block_display,tag=eco_losa,scores={eco_vida=158}] run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{translation:[-0.5f,-0.2f,-0.5f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_escombro,scores={eco_vida=158}] run data merge entity @s {start_interpolation:0,interpolation_duration:6,transformation:{translation:[-0.2f,1.8f,-0.2f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_escombro,scores={eco_vida=151}] run data merge entity @s {start_interpolation:0,interpolation_duration:9,transformation:{translation:[-0.2f,-0.7f,-0.2f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_kaleido,scores={eco_vida=78}] run function elegidos:anim/kaleido_abrir
execute if entity @s[type=minecraft:block_display,tag=eco_kaleido,scores={eco_vida=16}] run data merge entity @s {start_interpolation:0,interpolation_duration:15,transformation:{scale:[0f,0f,0f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_losa,scores={eco_vida=20}] run data merge entity @s {start_interpolation:0,interpolation_duration:19,transformation:{translation:[-0.5f,-1.2f,-0.5f]}}
execute if entity @s[type=minecraft:block_display,tag=eco_hoyo,scores={eco_vida=20}] run data merge entity @s {start_interpolation:0,interpolation_duration:19,transformation:{scale:[0f,1f,0f],translation:[0f,0f,0f]}}
execute if score @s eco_vida matches ..0 run function elegidos:anim/temp_fin
