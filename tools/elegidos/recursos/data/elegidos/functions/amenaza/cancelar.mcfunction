scoreboard players set #aviso eco_var 0
scoreboard players set #armado eco_var 0
schedule clear elegidos:voz/k04
schedule clear elegidos:amenaza/mapa
kill @e[type=minecraft:zombie,tag=eco_pollo]
tellraw @s {"text":"[Elegidos] Aviso de amenaza cancelado.","color":"aqua"}
