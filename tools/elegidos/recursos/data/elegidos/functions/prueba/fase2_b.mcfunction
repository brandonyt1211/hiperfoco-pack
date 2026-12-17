execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run function elegidos:fase2/preparar
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] run icinematics play elegidos/prueba_fase2 @a[distance=..64]
schedule function elegidos:fase2/glitch 1s
schedule function elegidos:fase2/glitch2 50t
schedule function elegidos:fase2/romper 90t
schedule function elegidos:prueba/fase2_fin 15s
schedule function elegidos:prueba/limpiar 24s
