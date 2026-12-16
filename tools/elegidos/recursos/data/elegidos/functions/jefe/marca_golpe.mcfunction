particle minecraft:explosion ~ ~0.5 ~ 0.5 0.2 0.5 0 3 force
particle minecraft:dust 1 0 0.86 2 ~ ~1 ~ 0.8 1 0.8 0 40 force
playsound minecraft:block.respawn_anchor.deplete hostile @a ~ ~ ~ 1.2 0.6
execute as @a[distance=..2.2,gamemode=!spectator,gamemode=!creative] run damage @s 10 minecraft:magic
kill @s
