execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run particle minecraft:block minecraft:dirt ~ ~0.1 ~ 1.5 0 1.5 0 25 force
execute at @e[type=minecraft:chicken,tag=eco_pollo,limit=1] run playsound minecraft:entity.warden.dig hostile @a ~ ~ ~ 1 0.6
schedule function elegidos:intro/temblor2 2s
