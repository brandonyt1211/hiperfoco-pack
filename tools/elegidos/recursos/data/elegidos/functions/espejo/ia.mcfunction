# Cada 8 s el Espejo lanza la Ilusión (además de su ceguera y sus clones propios de ilusionador)
particle minecraft:dust 0.5 0.9 1 1 ~ ~1.2 ~ 0.3 0.6 0.3 0 2 normal
scoreboard players add @s eco_t 1
execute if score @s eco_t matches 160.. run function elegidos:espejo/ilusion
