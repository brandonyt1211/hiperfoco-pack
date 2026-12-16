tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Si caigo, el Eco me recordará. ¿A ustedes quién los recordará?","color":"red","italic":true,"bold":false}]
execute as @a[distance=..64] at @s run playsound elegidos:voz.h15 voice @s ~ ~ ~ 1 1
title @a[distance=..64] actionbar [{"text":"Heraldo del Eco: ","color":"light_purple","bold":true},{"text": "Si caigo, el Eco me recordará. ¿A ustedes quién los recordará?", "color": "white", "italic": true}]
