# Pulso del Eco: daño y lanzamiento a quien esté a 7 bloques
scoreboard players set #pulso eco_t 0
function elegidos:ataque/c2
particle minecraft:sonic_boom ~ ~1 ~ 2 0.5 2 0 12 force
particle minecraft:dust 0 0 0 3 ~ ~0.5 ~ 4 0.3 4 0 80 force
playsound minecraft:entity.warden.sonic_boom hostile @a ~ ~ ~ 2 0.7
execute if entity @s[type=minecraft:giant] as @a[distance=..10,gamemode=!spectator,gamemode=!creative] run damage @s 8 minecraft:magic
execute if entity @s[type=minecraft:iron_golem] as @a[distance=..8,gamemode=!spectator,gamemode=!creative] run damage @s 9 minecraft:magic
execute if entity @s[type=minecraft:wither_skeleton] as @a[distance=..7,gamemode=!spectator,gamemode=!creative] run damage @s 8 minecraft:magic
effect give @a[distance=..7,gamemode=!spectator,gamemode=!creative] minecraft:levitation 1 3 true
