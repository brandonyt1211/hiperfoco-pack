# Distancia aproximada en el plano (máx + 0,41·mín), sin raíces
execute store result score @s eco_px run data get entity @s Pos[0]
execute store result score @s eco_pz run data get entity @s Pos[2]
scoreboard players operation @s eco_px -= #ax eco_var
scoreboard players operation @s eco_pz -= #az eco_var
execute if score @s eco_px matches ..-1 run scoreboard players operation @s eco_px *= #-1 eco_var
execute if score @s eco_pz matches ..-1 run scoreboard players operation @s eco_pz *= #-1 eco_var
scoreboard players operation @s eco_dist = @s eco_px
scoreboard players operation @s eco_dist > @s eco_pz
scoreboard players operation @s eco_min = @s eco_px
scoreboard players operation @s eco_min < @s eco_pz
scoreboard players operation @s eco_min *= #41 eco_var
scoreboard players operation @s eco_min /= #100 eco_var
scoreboard players operation @s eco_dist += @s eco_min
execute if score @s eco_dist matches 16.. run title @s actionbar [{"text":"⚠ Amenaza a ","color":"light_purple"},{"score":{"name":"@s","objective":"eco_dist"},"color":"yellow","bold":true},{"text":" bloques","color":"light_purple"}]
execute if score @s eco_dist matches ..15 run title @s actionbar {"text":"⚠ Están cerca. Lleguen al centro...","color":"red"}
