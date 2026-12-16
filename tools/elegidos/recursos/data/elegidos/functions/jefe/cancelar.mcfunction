scoreboard players set #jefe eco_var 0
schedule clear elegidos:jefe/invocar
schedule clear elegidos:jefe/comenzar
schedule clear elegidos:jefe/reanudar
schedule clear elegidos:espejo/liberar
schedule clear elegidos:evento/jefe_2
schedule clear elegidos:evento/jefe_3
bossbar set elegidos:jefe visible false
kill @e[type=minecraft:wither_skeleton,tag=eco_jefe]
kill @e[type=minecraft:illusioner,tag=eco_espejo]
kill @e[type=minecraft:illusioner,tag=eco_ilusion]
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
kill @e[type=minecraft:marker,tag=eco_jefe_pos]
tellraw @s {"text":"[Elegidos] Combate cancelado.","color":"yellow"}
