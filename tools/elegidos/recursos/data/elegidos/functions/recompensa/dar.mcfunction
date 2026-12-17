# Para cada jugador (se ejecuta como él)
give @s mythicmetals:steel_sword{display:{Name:'{"text":"Hoja del Eco","color":"light_purple","italic":false}',Lore:['{"text":"Acero templado en el Mundo Cero.","color":"gray","italic":true}','{"text":"Botín del Heraldo del Eco","color":"dark_purple","italic":false}']},Enchantments:[{id:"minecraft:unbreaking",lvl:2s}]} 1
loot give @s loot elegidos:recompensa/artefacto
give @s minecraft:totem_of_undying 1
give @s minecraft:golden_apple 2
give @s waystones:return_scroll 2
give @s sophisticatedbackpacks:backpack 1
xp add @s 20 levels
tellraw @s [{"text":"[Elegidos] ","color":"light_purple"},{"text":"Botín: Hoja del Eco (acero), un artefacto al azar, tótem, 2 manzanas doradas, 2 pergaminos para volver, mochila y 20 niveles.","color":"yellow"}]
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1
