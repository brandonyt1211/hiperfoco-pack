tellraw @a[distance=..80] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Esto... no ha terminado. Volveré.","color":"red","italic":true,"bold":false}]
execute as @a[distance=..80] at @s run playsound elegidos:voz.h18 voice @s ~ ~ ~ 1 1
title @a[distance=..80] times 5 70 15
title @a[distance=..80] subtitle {"text":"Esto... no ha terminado.","color":"gray","italic":true}
title @a[distance=..80] title {"text":"Volveré.","color":"dark_purple","bold":true}
