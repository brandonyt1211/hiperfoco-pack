# Diálogo antes de pelear: el Heraldo sigue quieto e invulnerable mientras habla; luego empieza el combate.
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run function elegidos:voz/h09
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe] at @s run particle minecraft:reverse_portal ~ ~1.2 ~ 0.5 1 0.5 0.05 80 force
schedule function elegidos:jefe/prepelea_2 75t
