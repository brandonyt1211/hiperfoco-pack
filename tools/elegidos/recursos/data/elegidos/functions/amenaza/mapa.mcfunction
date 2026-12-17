scoreboard players set #aviso eco_var 1
execute as @a at @s run playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 1 0.6
tellraw @a ""
tellraw @a [{"text":"⚠ ","color":"red"},{"text":"Amenaza localizada en ","color":"white"},{"text":"X ","color":"gray"},{"score":{"name":"#ax","objective":"eco_var"},"color":"yellow"},{"text":"  Y ","color":"gray"},{"score":{"name":"#ay","objective":"eco_var"},"color":"yellow"},{"text":"  Z ","color":"gray"},{"score":{"name":"#az","objective":"eco_var"},"color":"yellow"}]
tellraw @a [{"text":"Toca el punto para guardarlo en JourneyMap → ","color":"gray"},{"text":"[name:\"Amenaza\", x:","color":"light_purple"},{"score":{"name":"#ax","objective":"eco_var"},"color":"light_purple"},{"text":", y:","color":"light_purple"},{"score":{"name":"#ay","objective":"eco_var"},"color":"light_purple"},{"text":", z:","color":"light_purple"},{"score":{"name":"#az","objective":"eco_var"},"color":"light_purple"},{"text":", dim:minecraft:overworld]","color":"light_purple"}]
tellraw @a {"text":"Busquen el rayo de luz en el cielo. La distancia sale abajo de la pantalla.","color":"gray","italic":true}
tellraw @a ""
