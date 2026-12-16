data merge entity @e[type=minecraft:block_display,tag=eco_portal_marco,limit=1] {start_interpolation:0,interpolation_duration:30,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-5.5f,0f,-0.25f],scale:[11f,17f,0.5f]}}
data merge entity @e[type=minecraft:block_display,tag=eco_portal_cara,limit=1] {start_interpolation:0,interpolation_duration:30,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-4.5f,1f,-0.25f],scale:[9f,15f,0.5f]}}
scoreboard players set #portal eco_t 0
function elegidos:retirada/portal_brillo
schedule function elegidos:retirada/retroceder 40t
