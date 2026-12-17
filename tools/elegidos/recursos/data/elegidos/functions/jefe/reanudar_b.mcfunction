scoreboard players set #jefe eco_var 2
execute at @e[tag=eco_jefe,limit=1] run title @a[distance=..64] actionbar {"text":"¡El Heraldo Quebrado viene por ustedes!","color":"aqua","bold":true}
execute at @e[tag=eco_jefe,limit=1] run function elegidos:voz/h13
