scoreboard players set #jefe eco_var 0
schedule clear elegidos:jefe/invocar
schedule clear elegidos:jefe/comenzar
schedule clear elegidos:jefe/prepelea_2
schedule clear elegidos:jefe/prepelea_3
schedule clear elegidos:jefe/reanudar
schedule clear elegidos:fase2/romper
schedule clear elegidos:fase2/espejos
schedule clear elegidos:intro/agarrar
schedule clear elegidos:intro/convertir
schedule clear elegidos:intro/absorber
schedule clear elegidos:intro/temblor
schedule clear elegidos:espejo/liberar
schedule clear elegidos:evento/jefe_2
schedule clear elegidos:evento/jefe_3
bossbar set elegidos:jefe visible false
kill @e[tag=eco_jefe]
kill @e[type=minecraft:zombie,tag=eco_pollo]
kill @e[tag=eco_cubo_error]
kill @e[type=minecraft:armor_stand,tag=eco_ancla_f2]
scoreboard players reset #dijo eco_var
kill @e[type=minecraft:illusioner,tag=eco_espejo]
kill @e[type=minecraft:illusioner,tag=eco_ilusion]
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
kill @e[type=minecraft:marker,tag=eco_jefe_pos]
tellraw @s {"text":"[Elegidos] Combate cancelado.","color":"yellow"}
schedule clear elegidos:retirada/hablar
schedule clear elegidos:voz/h18_grito
schedule clear elegidos:retirada/portal
schedule clear elegidos:retirada/retroceder
kill @e[type=minecraft:giant,tag=eco_vencido]
kill @e[type=minecraft:block_display,tag=eco_portal]
scoreboard players set #pcarga eco_t 0
scoreboard players set #atq eco_t 0
scoreboard players set #aviso eco_var 0
scoreboard players set #armado eco_var 0
schedule clear elegidos:fase/drenar
schedule clear elegidos:fase/espasmo
schedule clear elegidos:fase/espasmo2
schedule clear elegidos:fase/voz
schedule clear elegidos:fase/transformar
schedule clear elegidos:fase/llenar
schedule clear elegidos:jefe/reanudar_b
schedule clear elegidos:jefe/reanudar3
schedule clear elegidos:jefe/reanudar3_b
schedule clear elegidos:fase3/romper
kill @e[type=minecraft:iron_golem,tag=eco_jefe]
