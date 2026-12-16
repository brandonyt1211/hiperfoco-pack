function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba del despertar aquí, solo para ti (40 s). No se marca nada ni cambia el clima.","color":"aqua"}
icinematics play elegidos/prueba_despertar @s
schedule function elegidos:prueba/despertar_elevar 19s
schedule function elegidos:prueba/limpiar 42s
