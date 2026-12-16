execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run give @a[distance=..64] minecraft:nether_star 1
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run give @a[distance=..64] minecraft:totem_of_undying 1
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run xp add @a[distance=..64] 30 levels
stopsound @a music
tellraw @a [{"text":"[Elegidos] ","color":"light_purple"},{"text":"El Heraldo del Eco cayó. Pero en la lista hay un nombre que nadie puede leer...","color":"gray","italic":true}]
