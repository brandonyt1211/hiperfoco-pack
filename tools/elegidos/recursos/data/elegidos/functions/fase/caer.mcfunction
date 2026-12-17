# Se acabó la vida de esta fase (se ejecuta como el jefe). Mira a los jugadores, los reúne delante de él
# y empieza la cinemática del cambio de fase (20 s): se dobla vencido, dice su frase, se rompe y sale la forma nueva.
scoreboard players set #jefe eco_var 3
scoreboard players operation #drena eco_var = #vida eco_var
data merge entity @s {Motion:[0.0d,0.0d,0.0d]}
tp @s ~ ~ ~ facing entity @p[gamemode=!spectator] feet
execute at @s rotated as @s rotated ~ 0 run function elegidos:fase/caer_b
