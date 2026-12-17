# Borra todo lo de la prueba y deja el evento en cero
function elegidos:evento/_detener
kill @e[tag=eco_prueba_obj]
kill @e[type=minecraft:armor_stand,tag=eco_prueba]
stopsound @a music
scoreboard players set #prueba eco_var 0
schedule clear elegidos:prueba/victoria_2
schedule clear elegidos:prueba/jefe_invocar
bossbar set elegidos:jefe players
