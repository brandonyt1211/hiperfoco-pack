# Fase 2: el esqueleto se rompe en cubos error y de la tierra sale su forma real, gigante
scoreboard players set #fase eco_var 2
scoreboard players set #jefe eco_var 3
scoreboard players set #pmax eco_var 90
scoreboard players set #paviso eco_var 70
scoreboard players set #pulso eco_t 0
scoreboard players set #pisomax eco_var 50
function elegidos:fase2/preparar
effect give @a[distance=..64] minecraft:resistance 17 4 true
icinematics play elegidos/jefe_fase2 @a[distance=..64]
bossbar set elegidos:jefe color pink
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 2500ms
schedule function elegidos:fase2/romper 90t
schedule function elegidos:fase2/espejos 9s
schedule function elegidos:jefe/reanudar 15s
