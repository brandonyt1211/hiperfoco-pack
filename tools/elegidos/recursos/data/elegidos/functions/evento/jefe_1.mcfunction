function elegidos:evento/lider
scoreboard players set #jefe eco_var 1
title @a times 10 120 20
title @a subtitle {"text":"Prepárense. No hay vuelta atrás.","color":"gray","italic":true}
title @a title {"text":"El Eco los llama","color":"dark_purple","bold":true}
execute as @a at @s run playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 1 0.6
schedule function elegidos:evento/jefe_2 112t
function elegidos:voz/n13
