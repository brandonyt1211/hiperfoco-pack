# Los Elegidos del Caos: contadores y barra del jefe
scoreboard objectives add eco_t dummy
scoreboard objectives add eco_var dummy
scoreboard objectives add eco_vida dummy
bossbar add elegidos:jefe {"text":"Heraldo del Eco","color":"light_purple","bold":true}
bossbar set elegidos:jefe color purple
bossbar set elegidos:jefe style notched_10
bossbar set elegidos:jefe max 600
execute unless score #jefe eco_var matches -2147483648..2147483647 run scoreboard players set #jefe eco_var 0
execute unless score #jefe eco_var matches 2..3 run bossbar set elegidos:jefe visible false
