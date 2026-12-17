scoreboard players add #llena eco_var 10
execute if score #lmax eco_var matches 800 run scoreboard players add #llena eco_var 10
execute if score #llena eco_var > #lmax eco_var run scoreboard players operation #llena eco_var = #lmax eco_var
execute store result bossbar elegidos:jefe value run scoreboard players get #llena eco_var
execute at @e[tag=eco_jefe,limit=1] run playsound minecraft:block.note_block.chime hostile @a[distance=..48] ~ ~ ~ 0.35 1.2
execute if score #llena eco_var < #lmax eco_var run schedule function elegidos:fase/llenar 1t
