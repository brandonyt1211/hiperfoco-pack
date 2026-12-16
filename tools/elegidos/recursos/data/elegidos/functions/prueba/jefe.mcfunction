function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba de la aparición del jefe aquí, solo para ti (25 s). El jefe de prueba no ataca y desaparece al terminar.","color":"aqua"}
icinematics play elegidos/prueba_jefe @s
schedule function elegidos:prueba/jefe_invocar 2s
schedule function elegidos:prueba/limpiar 27s
