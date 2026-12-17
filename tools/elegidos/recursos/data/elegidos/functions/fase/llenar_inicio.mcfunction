# La barra de la nueva fase se llena desde cero (en unos 2 segundos)
scoreboard players set #llena eco_var 0
bossbar set elegidos:jefe max 400
execute if score #lmax eco_var matches 800 run bossbar set elegidos:jefe max 800
bossbar set elegidos:jefe value 0
bossbar set elegidos:jefe visible true
function elegidos:fase/llenar
