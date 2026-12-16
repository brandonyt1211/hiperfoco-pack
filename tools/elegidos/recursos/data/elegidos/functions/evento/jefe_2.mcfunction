execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run forceload add ~ ~
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run tp @a[gamemode=!spectator] ^ ^ ^-6 facing ^ ^1.5 ^4
effect give @a minecraft:resistance 50 4 true
schedule function elegidos:evento/jefe_3 1s
