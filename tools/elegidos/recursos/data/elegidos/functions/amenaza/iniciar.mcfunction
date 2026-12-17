
scoreboard players set #armado eco_var 1
scoreboard players set #aviso_t eco_t 0
execute store result score #ax eco_var run data get entity @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] Pos[0]
execute store result score #ay eco_var run data get entity @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] Pos[1]
execute store result score #az eco_var run data get entity @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] Pos[2]
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run forceload add ~ ~
# el zombi chiquito ya está ahí cuando lleguen
kill @e[type=minecraft:zombie,tag=eco_pollo]
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run function elegidos:intro/pollo
tag @e[tag=eco_nuevo_pollo] remove eco_nuevo_pollo
# Kenji_Nak habla (cinemática de 12 s centrada en quien habla) y al final se marca el lugar en el mapa
icinematics play elegidos/aviso @a
schedule function elegidos:amenaza/mapa 241t
