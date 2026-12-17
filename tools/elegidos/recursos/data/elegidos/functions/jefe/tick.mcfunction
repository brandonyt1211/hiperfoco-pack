# Vida de la fase actual; al vaciarse, la fase cae (animación) y empieza la siguiente.
execute as @e[tag=eco_jefe,limit=1] store result score #vida eco_var run data get entity @s Health
execute if score #fase eco_var matches 1..2 if score #vida eco_var matches ..25 as @e[tag=eco_jefe,limit=1] at @s run function elegidos:fase/caer
execute if score #fase eco_var matches 3 if score #vida eco_var matches ..60 as @e[type=minecraft:giant,tag=eco_jefe,limit=1] at @s run function elegidos:retirada/rendirse
# Si un golpe enorme lo mata de una vez, la fase igual cae desde donde estaba
execute if score #jefe eco_var matches 2 if score #fase eco_var matches 1..2 unless entity @e[tag=eco_jefe] at @e[type=minecraft:marker,tag=eco_jefe_pos,limit=1] run function elegidos:fase/caer_muerto
execute if score #jefe eco_var matches 2 if score #fase eco_var matches 3 unless entity @e[tag=eco_jefe] at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] if entity @a[distance=..64] run function elegidos:jefe/derrotado
execute if score #jefe eco_var matches 2 as @e[tag=eco_jefe,limit=1] at @s run function elegidos:jefe/ia
execute as @e[type=minecraft:illusioner,tag=eco_espejo,tag=!eco_surge] at @s run function elegidos:espejo/ia
execute as @e[type=minecraft:marker,tag=eco_marca] at @s run function elegidos:jefe/marca
