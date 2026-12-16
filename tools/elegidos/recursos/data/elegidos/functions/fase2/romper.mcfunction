# El cuerpo pequeño estalla en cubos error; el gigante sube 12 bloques desde la tierra
execute at @e[tag=eco_transforma,limit=1] run function elegidos:anim/esquirlas
execute at @e[tag=eco_transforma,limit=1] run particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
execute at @e[tag=eco_transforma,limit=1] run playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 3 0.6
execute at @e[tag=eco_transforma,limit=1] run playsound minecraft:block.glass.break hostile @a ~ ~ ~ 3 0.5
execute at @e[tag=eco_transforma,limit=1] run function elegidos:anim/grieta
execute at @e[tag=eco_transforma,limit=1] positioned ~2 ~ ~ run function elegidos:anim/grieta
execute at @e[tag=eco_transforma,limit=1] positioned ~-2 ~ ~ run function elegidos:anim/grieta
execute as @e[tag=eco_transforma,tag=!eco_prueba_obj,limit=1] at @s rotated as @e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1] run summon minecraft:giant ~ ~-12 ~ {Tags:["eco_jefe","eco_surge","eco_surge_grande","eco_gigante_nuevo"],CustomName:'{"text":"Heraldo del Eco, Despierto","color":"dark_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,Health:300.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d},{Name:"minecraft:generic.armor",Base:16.0d},{Name:"minecraft:generic.armor_toughness",Base:8.0d},{Name:"minecraft:generic.knockback_resistance",Base:1.0d}],ArmorItems:[{},{},{},{}],HandItems:[{},{}],DeathLootTable:"minecraft:empty"}
execute as @e[tag=eco_transforma,tag=eco_prueba_obj,limit=1] at @s run summon minecraft:giant ~ ~-12 ~ {Tags:["eco_jefe_prueba","eco_prueba_obj","eco_surge","eco_surge_grande","eco_gigante_nuevo"],CustomName:'{"text":"Heraldo del Eco, Despierto","color":"dark_purple","bold":true}',CustomNameVisible:1b,PersistenceRequired:1b,NoAI:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,Health:300.0f,Attributes:[{Name:"minecraft:generic.max_health",Base:600.0d},{Name:"minecraft:generic.armor",Base:16.0d},{Name:"minecraft:generic.armor_toughness",Base:8.0d},{Name:"minecraft:generic.knockback_resistance",Base:1.0d}],ArmorItems:[{},{},{},{}],HandItems:[{},{}],DeathLootTable:"minecraft:empty"}
execute as @e[type=minecraft:giant,tag=eco_gigante_nuevo] at @s rotated as @e[type=minecraft:armor_stand,tag=eco_ancla_f2,limit=1] run tp @s ~ ~ ~ ~ 0
execute if entity @e[type=minecraft:giant,tag=eco_gigante_nuevo,tag=eco_jefe] store result entity @e[type=minecraft:giant,tag=eco_gigante_nuevo,limit=1] Health float 1 run scoreboard players get #hp eco_var
tag @e[tag=eco_gigante_nuevo] remove eco_gigante_nuevo
function elegidos:anim/preparar_surgir
execute as @e[tag=eco_transforma] at @s run tp @s ~ -400 ~
kill @e[tag=eco_transforma]
bossbar set elegidos:jefe name {"text":"Heraldo del Eco, Despierto","color":"dark_purple","bold":true}
