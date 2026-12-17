# Fase 2 (se ejecuta como el jefe de la fase 1): se rompe y sale el Heraldo Quebrado. Sin enemigos extra.
scoreboard players set #fase eco_var 2
scoreboard players set #jefe eco_var 3
scoreboard players set #pmax eco_var 110
scoreboard players set #paviso eco_var 88
scoreboard players set #pulso eco_t 0
scoreboard players set #golpe eco_t 0
scoreboard players set #gcarga eco_t 0
scoreboard players set #lluvia eco_t 0
bossbar set elegidos:jefe color blue
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 50t
schedule function elegidos:fase2/romper 90t
schedule function elegidos:jefe/reanudar 15s
