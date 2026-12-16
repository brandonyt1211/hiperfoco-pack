# Ecos menores: invocaciones que viven 20 segundos
scoreboard players set #ecos eco_t 0
summon minecraft:vex ~ ~2 ~ {Tags:["eco_minion"],LifeTicks:400,CustomName:'{"text":"Eco menor","color":"dark_purple"}'}
summon minecraft:vex ~1 ~2 ~ {Tags:["eco_minion"],LifeTicks:400,CustomName:'{"text":"Eco menor","color":"dark_purple"}'}
summon minecraft:vex ~-1 ~2 ~ {Tags:["eco_minion"],LifeTicks:400,CustomName:'{"text":"Eco menor","color":"dark_purple"}'}
execute if score #fase eco_var matches 2.. run summon minecraft:vex ~ ~2 ~1 {Tags:["eco_minion"],LifeTicks:400,CustomName:'{"text":"Eco menor","color":"dark_purple"}'}
playsound minecraft:entity.evoker.prepare_summon hostile @a ~ ~ ~ 1.5 0.7
particle minecraft:witch ~ ~2 ~ 1 0.5 1 0 30 force
execute if predicate elegidos:mitad run tellraw @a[distance=..64] [{"text":"<Heraldo del Eco> ","color":"light_purple","bold":true},{"text":"Mis ecos recuerdan sus nombres.","color":"white","italic":true,"bold":false}]
