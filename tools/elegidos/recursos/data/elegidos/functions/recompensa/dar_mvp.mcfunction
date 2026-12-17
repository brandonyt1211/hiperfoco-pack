give @s minecraft:nether_star{display:{Name:'{"text":"Núcleo del Eco","color":"light_purple","italic":false}',Lore:['{"text":"Aún late. Sirve para un faro.","color":"gray","italic":true}']}} 1
loot give @s loot elegidos:recompensa/artefacto_raro
give @s paraglider:heart_container 1
title @a times 10 70 20
title @a subtitle [{"text":"MVP: ","color":"gray"},{"selector":"@s","color":"yellow"},{"text":" · ","color":"gray"},{"score":{"name":"#max_v","objective":"eco_dano"},"color":"red"},{"text":" de daño","color":"gray"}]
title @a title {"text":"¡HERALDO VENCIDO!","color":"light_purple","bold":true}
tellraw @a [{"text":"[Elegidos] ","color":"light_purple"},{"text":"MVP del combate: ","color":"white"},{"selector":"@s","color":"yellow"},{"text":" (","color":"gray"},{"score":{"name":"#max_v","objective":"eco_dano"},"color":"red"},{"text":" de daño). Extra: Núcleo del Eco, un artefacto raro y un contenedor de corazón.","color":"gray"}]
