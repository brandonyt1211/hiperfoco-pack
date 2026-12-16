function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba de la victoria aquí, solo para ti (18 s).","color":"aqua"}
icinematics play elegidos/prueba_victoria @s
schedule function elegidos:prueba/limpiar 20s
