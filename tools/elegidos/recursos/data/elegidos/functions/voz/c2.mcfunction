tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"No... todavía no.","color":"aqua","italic":true,"bold":false}]
execute as @a[distance=..64] at @s run playsound elegidos:voz.c2 voice @s ~ ~ ~ 1 1
title @a[distance=..64] actionbar [{"text":"Heraldo del Eco: ","color":"light_purple","bold":true},{"text": "No... todavía no.", "color":"yellow","italic":false}]
