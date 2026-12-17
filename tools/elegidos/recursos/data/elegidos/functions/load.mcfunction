# Los Elegidos del Caos: contadores y barra del jefe
scoreboard objectives add eco_t dummy
scoreboard objectives add eco_var dummy
scoreboard objectives add eco_vida dummy
bossbar add elegidos:jefe {"text":"Heraldo del Eco","color":"light_purple","bold":true}
bossbar set elegidos:jefe color purple
bossbar set elegidos:jefe style notched_10
bossbar set elegidos:jefe max 400
execute unless score #jefe eco_var matches -2147483648..2147483647 run scoreboard players set #jefe eco_var 0
execute unless score #jefe eco_var matches 2..3 run bossbar set elegidos:jefe visible false
# Aviso de amenaza: distancia hasta el jefe
scoreboard objectives add eco_px dummy
scoreboard objectives add eco_pz dummy
scoreboard objectives add eco_dist dummy
scoreboard objectives add eco_min dummy
scoreboard players set #-1 eco_var -1
scoreboard players set #41 eco_var 41
scoreboard players set #100 eco_var 100

scoreboard objectives add eco_dano minecraft.custom:minecraft.damage_dealt
scoreboard players set #10 eco_dano 10
