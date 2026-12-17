# El titán no muere: cae de rodillas. Se cambia por una copia quieta (vida máxima 7 = pose arrodillada en el modelo).
scoreboard players reset #vida eco_var
execute rotated ~ 0 run function elegidos:retirada/_vencido
tag @s remove eco_jefe
tp @s ~ -400 ~
kill @s
function elegidos:retirada/caer
execute as @e[type=minecraft:giant,tag=eco_vencido,limit=1] at @s rotated as @s rotated ~ 0 run function elegidos:retirada/escena
