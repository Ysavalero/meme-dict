meme_dict = {
    "LOL": "Una respuesta a algo gracioso",
    "CRINGE": "Algo raro o embarazoso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Expresión de ligera desaprobación",
    "CREEPY": "Aterrador o siniestro",
    "AGGRO": "Ponerse agresivo o enojado"
}

print("¡Hola!")
print("Bienvenido al diccionario de palabras modernas")
print("Escribe una palabra en MAYÚSCULAS para conocer su significado")
print()

for i in range(5):
    word = input("ingresa la palabra: ").upper()

    if word in meme_dict:
        print("Significado:", meme_dict[word])
    else:
        print("Esa palabra no está en el diccionario")

    print()
