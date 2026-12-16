# Fase 2: cinemática corta y el jefe libera a los Espejos del Eco (salen del suelo)
scoreboard players set #fase eco_var 2
scoreboard players set #jefe eco_var 3
scoreboard players set #pmax eco_var 90
scoreboard players set #paviso eco_var 70
scoreboard players set #pulso eco_t 0
data merge entity @s {NoAI:1b}
attribute @s minecraft:generic.movement_speed base set 0.36
effect give @a[distance=..64] minecraft:resistance 9 4 true
icinematics play elegidos/jefe_fase2 @a[distance=..64]
playsound minecraft:entity.wither.spawn hostile @a ~ ~ ~ 2 1.2
bossbar set elegidos:jefe color pink
schedule function elegidos:espejo/liberar 1s
schedule function elegidos:jefe/reanudar 8s
