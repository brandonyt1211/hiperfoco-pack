# Alguien llegó al centro de la arena: despierta el Heraldo (la presentación de siempre, sin teletransportar a nadie)
scoreboard players set #armado eco_var 0
scoreboard players set #aviso eco_var 0
tag @a remove eco_lider
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run tag @p[distance=..6,gamemode=!spectator] add eco_lider
scoreboard players set #jefe eco_var 1
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run effect give @a[distance=..64] minecraft:resistance 50 4 true
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] as @a[distance=..64] at @s run playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 1 0.5
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] run title @a[distance=..64] actionbar {"text":"...","color":"dark_gray"}
# todos quedan reunidos frente al lugar donde saldrá el jefe, mirándolo
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] rotated as @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^-3 run spreadplayers ~ ~ 1 4 false @a[distance=..90]
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] as @a[distance=..90] at @s run tp @s ~ ~ ~ facing entity @e[type=minecraft:zombie,tag=eco_pollo,limit=1] feet
schedule function elegidos:evento/jefe_3 40t
