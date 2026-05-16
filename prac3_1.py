import json

datos = {
    "chiste":{
        "chiste1": "Epitafio de una suegra: Aquí descansa doña María, y en casa descansamos todos",
        "chiste2": "Una madre le dice a su hija ciega: si te vuelves a portar mal, te cambio los muebles de lugar.",
        "chiste3": "¿En qué se parecen un matrimonio y un tornado? En que en ambos casos, primero se pierde la casa y luego el coche.",
        "chiste4": "Doctor, ¿tendré cura? Por supuesto, cura, misa y funeral.",
        "chiste5": "No necesitas un paracaídas para hacer paracaidismo. Necesitas un paracaídas para hacer paracaidismo dos veces.",
        "chiste6": "¿Conoces la frase 'la basura de un hombre es el tesoro de otro'? Maravilloso dicho, horrible manera de descubrir que fuiste adoptado.",
        "chiste7": "¿Por qué los pájaros no usan Facebook? Porque ya tienen Twitter.",
        "chiste8": "Hoy le he preguntado a mi teléfono: 'Siri, ¿por qué sigo soltero?'. Y ha activado la cámara frontal.",
        "chiste9": "Un hombre despierta de un coma. Su mujer se cambia de ropa negra y se queja: 'No me puedo fiar de ti para nada, ¿verdad?'.",
        "chiste10": "Si donas un riñón, todo el mundo te quiere y eres un héroe. Pero dona cinco y de repente todo el mundo se pone a gritar.",
        "chiste11": "Mi abuelo decía que mi generación depende demasiado de la última tecnología. Así que le desconecté de la respiración asistida.",
        "chiste12": "¡Tengo un pez que sabe bailar breakdance! Vale, solo durante 20 segundos, y solo una vez."

    }
}
'''
with open("comando.json","w",encoding="utf-8") as archivo:
    json.dump(datos,archivo,indent=4,ensure_ascii=False)
'''
with open("chistes.json","w",encoding="utf-8")as archivo:
    json.dump(datos,archivo,indent=4,ensure_ascii=False)    