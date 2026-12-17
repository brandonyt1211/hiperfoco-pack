# El Heraldo del Eco sale del infierno: grieta en el suelo y sube 2,6 bloques entre fuego de almas
kill @e[type=minecraft:wither_skeleton,tag=eco_jefe]
kill @e[type=minecraft:marker,tag=eco_jefe_pos]
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run function elegidos:anim/grieta
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^-2.6 ^4 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe","eco_surge","eco_jefe_intro"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,NoGravity:1b,Invulnerable:1b,Health:400.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d},{Name:"minecraft:generic.armor",Base:14.0d},{Name:"minecraft:generic.armor_toughness",Base:6.0d},{Name:"minecraft:generic.attack_damage",Base:12.0d},{Name:"minecraft:generic.movement_speed",Base:0.3d},{Name:"minecraft:generic.knockback_resistance",Base:0.85d},{Name:"minecraft:generic.follow_range",Base:48.0d}],HandItems:[{id:"minecraft:netherite_sword",Count:1b,tag:{Enchantments:[{id:"minecraft:sharpness",lvl:3s}]}},{}],HandDropChances:[0.0f,0.0f],ArmorItems:[{},{},{},{}],ArmorDropChances:[0.0f,0.0f,0.0f,0.0f],DeathLootTable:"minecraft:empty"}
execute at @e[type=minecraft:armor_stand,tag=eco_p_arena,limit=1] positioned ^ ^ ^4 run summon minecraft:marker ~ ~ ~ {Tags:["eco_jefe_pos"]}
function elegidos:anim/preparar_surgir
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe,limit=1] at @s run tp @s ~ ~ ~ facing entity @p[gamemode=!spectator]
bossbar set elegidos:jefe name {"text":"Heraldo del Eco","color":"light_purple","bold":true}
bossbar set elegidos:jefe max 400
bossbar set elegidos:jefe value 400
bossbar set elegidos:jefe color purple
bossbar set elegidos:jefe visible false
