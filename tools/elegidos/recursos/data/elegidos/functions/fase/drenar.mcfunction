# La barra de vida se vacía de golpe, con sonido
scoreboard players remove #drena eco_var 14
execute if score #drena eco_var matches ..0 run scoreboard players set #drena eco_var 0
execute store result bossbar elegidos:jefe value run scoreboard players get #drena eco_var
execute at @e[tag=eco_jefe,limit=1] run playsound minecraft:block.note_block.bass hostile @a[distance=..48] ~ ~ ~ 0.6 0.5
execute if score #drena eco_var matches 1.. run schedule function elegidos:fase/drenar 1t
