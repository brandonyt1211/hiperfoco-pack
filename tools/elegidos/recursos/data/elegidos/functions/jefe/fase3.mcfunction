# Fase 3 (se ejecuta como el Heraldo Quebrado): se rompe y sube el titán, con el doble de vida y sus Espejos.
scoreboard players set #fase eco_var 3
scoreboard players set #jefe eco_var 3
scoreboard players set #pmax eco_var 70
scoreboard players set #paviso eco_var 50
scoreboard players set #pulso eco_t 0
scoreboard players set #pisomax eco_var 40
scoreboard players set #pcarga eco_t 0
scoreboard players set #lluvia eco_t 0
scoreboard players set #ecos eco_t 150
scoreboard players reset #dijo3 eco_var
function elegidos:fase2/preparar
effect give @a[distance=..64] minecraft:resistance 17 4 true
icinematics play elegidos/jefe_fase3 @a[distance=..64]
bossbar set elegidos:jefe color red
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 50t
schedule function elegidos:fase3/romper 90t
schedule function elegidos:fase2/espejos 9s
schedule function elegidos:jefe/reanudar3 15s
