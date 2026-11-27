palabras = ["sol", "murciélago", "mar", "elefante", "luz"]

palabrasTresLetras = [palabra for palabra in palabras if len(palabra)>3]
print (palabrasTresLetras)

palabrasFor = []

# Ahora con un for
for palabra in palabras:
    if len(palabra)>3:
        palabrasFor.append(palabra)
        
print(palabrasFor)

# Una list comprehension crea una lista nueva de forma compacta. Su estructura es:
# [resultado for elemento in colección if condición]

# En tu archivo, esta línea:
# palabrasTresLetras = [palabra for palabra in palabras if len(palabra) > 3]

# recorre palabras, conserva las palabras con más de 3 letras y las guarda en una lista nueva. El bucle for que tienes debajo hace lo mismo, pero paso a paso. Ambos dan:
# ["murciélago", "elefante"]
