# Muerte del Heraldo: estalla en fragmentos del Eco y el suelo se lo traga
particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
particle minecraft:dust 1 0 0.86 2 ~ ~1.5 ~ 1.5 2 1.5 0 250 force
particle minecraft:dust 0 0 0 2 ~ ~1.5 ~ 1.2 1.8 1.2 0 150 force
particle minecraft:sculk_soul ~ ~1 ~ 0.8 1.5 0.8 0.05 60 force
particle minecraft:end_rod ~ ~12 ~ 0.2 12 0.2 0 200 force
playsound minecraft:entity.wither.death hostile @a ~ ~ ~ 3 0.7
playsound minecraft:block.end_portal.spawn hostile @a ~ ~ ~ 2 0.6
function elegidos:anim/grieta
