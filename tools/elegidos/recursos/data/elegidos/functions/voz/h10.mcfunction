tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Mis ecos recuerdan sus nombres.","color":"white","italic":true,"bold":false}]
execute as @a[distance=..64] at @s run playsound elegidos:voz.h10 voice @s ~ ~ ~ 1 1
title @a[distance=..64] actionbar [{"text":"Heraldo del Eco: ","color":"light_purple","bold":true},{"text": "Mis ecos recuerdan sus nombres.", "color": "white", "italic": true}]
