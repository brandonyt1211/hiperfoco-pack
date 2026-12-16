execute unless entity @e[type=minecraft:wither_skeleton,tag=eco_jefe] run function elegidos:jefe/invocar
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe,tag=eco_surge] at @s run function elegidos:anim/surgir_fin
data merge entity @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] {NoAI:0b,Invulnerable:0b,NoGravity:0b}
tag @e[tag=eco_jefe_intro] remove eco_jefe_intro
scoreboard players reset #dijo eco_var
kill @e[type=minecraft:chicken,tag=eco_pollo]
scoreboard players set #jefe eco_var 2
scoreboard players set #fase eco_var 1
scoreboard players set #pmax eco_var 120
scoreboard players set #paviso eco_var 100
scoreboard players set #pulso eco_t 0
scoreboard players set #salto eco_t 0
scoreboard players set #ecos eco_t 0
scoreboard players set #lluvia eco_t 0
bossbar set elegidos:jefe visible true
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run title @a[distance=..64] actionbar {"text":"¡Derroten al Heraldo del Eco!","color":"light_purple","bold":true}
execute as @a at @s run playsound minecraft:entity.wither.ambient hostile @s ~ ~ ~ 1 0.5
tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Vengan. He olvidado mundos enteros; ustedes no serán difíciles.","color":"white","italic":true,"bold":false}]
