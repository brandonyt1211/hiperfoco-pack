weather thunder 90
time set 18000
effect give @a[tag=eco_lider] minecraft:glowing 12 0 true
execute at @a[tag=eco_lider] run particle minecraft:flash ~ ~1 ~ 0 0 0 0 1 force
effect give @a[tag=eco_lider] minecraft:levitation 2 0 true
effect give @a[tag=eco_lider] minecraft:slow_falling 10 0 true
execute at @a[tag=eco_lider] run particle minecraft:end_rod ~ ~ ~ 0.8 0.1 0.8 0.08 120 force
