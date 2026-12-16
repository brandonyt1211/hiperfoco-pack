function elegidos:prueba/_punto
execute at @e[type=minecraft:armor_stand,tag=eco_prueba,limit=1] positioned ^ ^ ^5 run summon minecraft:wither_skeleton ~ ~ ~ {Tags:["eco_jefe_prueba","eco_prueba_obj"],CustomName:'{"text":"Heraldo del Eco","color":"light_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,NoGravity:1b,Invulnerable:1b,Health:600.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d},{Name:"minecraft:generic.armor",Base:14.0d},{Name:"minecraft:generic.armor_toughness",Base:6.0d},{Name:"minecraft:generic.attack_damage",Base:12.0d},{Name:"minecraft:generic.movement_speed",Base:0.3d},{Name:"minecraft:generic.knockback_resistance",Base:0.85d},{Name:"minecraft:generic.follow_range",Base:48.0d}],HandItems:[{id:"minecraft:netherite_sword",Count:1b,tag:{Enchantments:[{id:"minecraft:sharpness",lvl:3s}]}},{}],HandDropChances:[0.0f,0.0f],ArmorItems:[{},{},{},{}],ArmorDropChances:[0.0f,0.0f,0.0f,0.0f],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:wither_skeleton,tag=eco_jefe_prueba,limit=1] at @s run tp @s ~ ~ ~ facing entity @a[tag=eco_lider,limit=1]
tellraw @s {"text":"[Elegidos] Prueba de la fase 2: el jefe libera a los Espejos del Eco y lanzan sus ilusiones (solo para ti, no atacan).","color":"aqua"}
icinematics play elegidos/prueba_fase2 @s
schedule function elegidos:prueba/fase2_espejos 1s
schedule function elegidos:prueba/fase2_ilusion 9s
schedule function elegidos:prueba/limpiar 22s
