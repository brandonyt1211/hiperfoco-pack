tellraw @a[distance=..80] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Esto... no ha terminado... El Eco... nunca termina. ¡VOLVERÉ!","color":"red","italic":true,"bold":false}]
execute as @a[distance=..80] at @s run playsound elegidos:voz.h18 voice @s ~ ~ ~ 1 1
title @a[distance=..80] times 5 40 10
title @a[distance=..80] subtitle {"text":"Esto... no ha terminado... El Eco... nunca termina.","color":"yellow"}
title @a[distance=..80] title {"text":" ","color":"dark_purple"}
schedule function elegidos:voz/h18_grito 134t
