tag @a remove eco_lider
tag @s add eco_lider
tellraw @s {"text":"[Elegidos] Prueba de voces: narrador, Kenji_Nak y el Heraldo (fase 1 y fase 2). Si no oyes nada, revisa el volumen de «Voz» y que el launcher haya actualizado el mod.","color":"aqua"}
playsound elegidos:voz.n01 voice @s ~ ~ ~ 1 1
schedule function elegidos:prueba/voz_2 52t
