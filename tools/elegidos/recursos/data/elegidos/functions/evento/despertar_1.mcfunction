function elegidos:evento/lider
title @a times 10 120 20
title @a subtitle {"text":"Todos al Santuario...","color":"gray","italic":true}
title @a title {"text":"Algo despierta","color":"light_purple","bold":true}
execute as @a at @s run playsound minecraft:block.beacon.activate master @s ~ ~ ~ 1 0.6
schedule function elegidos:evento/despertar_2 148t
function elegidos:voz/n12
