# MVP: quien hizo más daño cuerpo a cuerpo durante el combate (estadística de daño causado, en décimas)
scoreboard players set #max eco_dano 0
execute as @a[tag=eco_premiado] run scoreboard players operation #max eco_dano > @s eco_dano
tag @a remove eco_mvp
execute if score #max eco_dano matches 1.. as @a[tag=eco_premiado] if score @s eco_dano = #max eco_dano run tag @s add eco_mvp_c
tag @a[tag=eco_mvp_c,limit=1,sort=random] add eco_mvp
tag @a remove eco_mvp_c
scoreboard players operation #max_v eco_dano = #max eco_dano
scoreboard players operation #max_v eco_dano /= #10 eco_dano
execute as @a[tag=eco_mvp,limit=1] run function elegidos:recompensa/dar_mvp
