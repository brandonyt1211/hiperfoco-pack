scoreboard players set #libre eco_var 1
execute unless score #prueba eco_var matches 1 if score #jefe eco_var matches 1.. run scoreboard players set #libre eco_var 0
execute unless score #prueba eco_var matches 1 if score #armado eco_var matches 1 run scoreboard players set #libre eco_var 0
execute if score #libre eco_var matches 0 run function elegidos:prueba/_ocupado
