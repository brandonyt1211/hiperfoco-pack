# El Heraldo del Eco: esqueleto del Mundo Cero con textura propia (ETF lo reconoce por su nombre)
kill @e[type=minecraft:wither_skeleton,tag=eco_jefe]
execute at @e[type=minecraft:marker,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,Health:600.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d},{Name:"minecraft:generic.armor",Base:14.0d},{Name:"minecraft:generic.armor_toughness",Base:6.0d},{Name:"minecraft:generic.attack_damage",Base:12.0d},{Name:"minecraft:generic.movement_speed",Base:0.3d},{Name:"minecraft:generic.knockback_resistance",Base:0.85d},{Name:"minecraft:generic.follow_range",Base:48.0d}],HandItems:[{id:"minecraft:netherite_sword",Count:1b,tag:{Enchantments:[{id:"minecraft:sharpness",lvl:3s}]}},{}],HandDropChances:[0.0f,0.0f],ArmorItems:[{},{},{},{}],ArmorDropChances:[0.0f,0.0f,0.0f,0.0f],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] at @s run tp @s ~ ~ ~ facing entity @p[gamemode=!spectator]
execute at @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.5 1.2 0.5 0.2 200 force
bossbar set elegidos:jefe max 600
bossbar set elegidos:jefe value 600
bossbar set elegidos:jefe color purple
bossbar set elegidos:jefe visible false
