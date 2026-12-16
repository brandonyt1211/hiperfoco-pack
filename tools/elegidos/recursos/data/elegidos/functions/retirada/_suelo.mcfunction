# Baja bloque a bloque hasta encontrar suelo (máximo 96 bloques)
scoreboard players add #prof eco_t 1
execute if score #prof eco_t matches ..96 if block ~ ~-1 ~ #elegidos:pasable positioned ~ ~-1 ~ run function elegidos:retirada/_suelo
execute if score #prof eco_t matches 1.. unless block ~ ~-1 ~ #elegidos:pasable run function elegidos:retirada/_aqui
execute if score #prof eco_t matches 97.. run function elegidos:retirada/_aqui
