# Prueba 6: te da a ti el botín del Heraldo (normal + MVP), para ver cómo queda. Da los ítems de verdad.
tag @a remove eco_premiado
tag @s add eco_premiado
function elegidos:recompensa/dar
scoreboard players set @s eco_dano 4200
function elegidos:recompensa/mvp
tag @a remove eco_premiado
