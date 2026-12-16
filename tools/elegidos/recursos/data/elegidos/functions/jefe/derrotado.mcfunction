scoreboard players set #jefe eco_var 0
bossbar set elegidos:jefe visible false
kill @e[type=minecraft:vex,tag=eco_minion]
kill @e[type=minecraft:marker,tag=eco_marca]
tag @a remove eco_lider
execute at @e[type=minecraft:marker,tag=eco_p_arena,limit=1] run tag @p[distance=..64] add eco_lider
execute at @e[type=minecraft:marker,tag=eco_p_arena,limit=1] run effect give @a[distance=..64] minecraft:resistance 20 4 true
execute at @e[type=minecraft:marker,tag=eco_p_arena,limit=1] run icinematics play elegidos/jefe_victoria @a[distance=..64]
schedule function elegidos:jefe/recompensa 19s
