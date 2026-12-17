# Solo para probar: deja al jefe casi sin vida en la fase actual, así se ve enseguida el cambio de fase
# (o, en la fase 3, cómo cae de rodillas y se retira).
execute unless score #jefe eco_var matches 2 run tellraw @s {"text":"[Elegidos] Solo funciona durante el combate (espera a que el jefe se pueda golpear).","color":"red"}
execute if score #jefe eco_var matches 2 if score #fase eco_var matches 1..2 run data merge entity @e[tag=eco_jefe,limit=1] {Health:20.0f}
execute if score #jefe eco_var matches 2 if score #fase eco_var matches 3 run data merge entity @e[tag=eco_jefe,limit=1] {Health:50.0f}
execute if score #jefe eco_var matches 2 run tellraw @s {"text":"[Elegidos] Fase saltada.","color":"aqua"}
