execute as @e[type=minecraft:iron_golem,tag=eco_jefe_prueba,limit=1] at @s run function elegidos:fase2/preparar
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] run icinematics play elegidos/prueba_fase3 @a[distance=..64]
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 50t
schedule function elegidos:fase3/romper 90t
schedule function elegidos:fase2/espejos 9s
schedule function elegidos:prueba/fase3_fin 15s
schedule function elegidos:prueba/fase2_ilusion 18s
schedule function elegidos:prueba/limpiar 30s
