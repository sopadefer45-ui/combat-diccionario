combat_dict = {"pogo": "Tecnica avanzada para manterte en el aire y no perder el impulso",
               "parry": "Uso especial de la espada para devolver proyectiles y ataques",
               "SoT": "Uso de las monedas de la tirachinas para lanzarlas con la espada o la pistola de paintball para lanzar la moneda teleridigira hacia el enemigo mas cercano", 
               "SoT pogo": "Una variante del SoT normal para ganar altura y ataque al mismo tiempo. es una tecnica muy avanzada", 
                "reaccion nuclear": "para hacer una reaccion nuclear se nesecita de una espada, bomba y lanzacohetes para lanzar la bomba al aire con la espada y pegarle con el lanza cohetes eliminara a los enemigos en una gran zona aunque la reaccion hace 50 de daño"}
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in combat_dict.keys():
    print("Significado", combat_dict[word])
else:
    print("no exite tal tecnica")
