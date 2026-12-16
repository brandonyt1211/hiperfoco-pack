function elegidos:prueba/_punto
tellraw @s {"text":"[Elegidos] Prueba de la presentación del jefe aquí, solo para ti (47 s). Nada ataca y todo se borra al terminar.","color":"aqua"}
icinematics play elegidos/prueba_jefe @s
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] positioned ^ ^ ^4 run function elegidos:intro/pollo
tag @e[tag=eco_nuevo_pollo] add eco_prueba_obj
tag @e[tag=eco_nuevo_pollo] remove eco_nuevo_pollo
schedule function elegidos:intro/temblor 14s
schedule function elegidos:prueba/jefe_invocar 20s
schedule function elegidos:intro/agarrar 23s
schedule function elegidos:intro/convertir 26s
schedule function elegidos:intro/absorber 30s
schedule function elegidos:prueba/limpiar 49s
