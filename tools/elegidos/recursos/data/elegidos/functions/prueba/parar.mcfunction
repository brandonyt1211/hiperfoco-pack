# Detiene cualquier prueba (también «todo seguido») y la borra
schedule clear elegidos:prueba/_todo2
schedule clear elegidos:prueba/_todo3
schedule clear elegidos:prueba/_todo4
schedule clear elegidos:prueba/_todo5
function elegidos:prueba/limpiar
tag @a remove eco_probador
tellraw @s {"text":"[Elegidos] Prueba detenida.","color":"yellow"}
