function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba del despertar aquí, solo para ti (40 s). Nadie más la ve y no se marca nada.","color":"aqua"}
icinematics play elegidos/prueba_despertar @s
schedule function elegidos:prueba/limpiar 42s
