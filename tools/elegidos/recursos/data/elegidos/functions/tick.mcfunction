execute if score #jefe eco_var matches 2 run function elegidos:jefe/tick
execute as @e[tag=eco_surge] at @s run function elegidos:anim/surgir
execute as @e[tag=eco_temp] run function elegidos:anim/temp
execute as @e[type=minecraft:chicken,tag=eco_pollo,tag=!eco_agarrado] at @s run function elegidos:intro/pollo_vivo
execute as @e[tag=eco_jefe_intro,tag=!eco_surge,limit=1] at @s run function elegidos:intro/sostener
execute if entity @e[type=minecraft:marker,tag=eco_p_santuario] run function elegidos:puntos/_migrar
execute if entity @e[type=minecraft:marker,tag=eco_p_arena] run function elegidos:puntos/_migrar
