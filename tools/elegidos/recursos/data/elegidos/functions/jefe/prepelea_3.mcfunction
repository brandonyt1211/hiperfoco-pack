execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run function elegidos:voz/h17
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run playsound minecraft:entity.warden.roar hostile @a[distance=..64] ~ ~ ~ 1.5 0.7
schedule function elegidos:jefe/comenzar 60t
