
# Forma Tradicional
cuadrados = []
for num in range (1,6):
    cuadrados.append(num**2)
print(cuadrados)

# Forma de comprensión
cuadrados = [num**2 for num in range (1,6)]
print (cuadrados)

# Las comprensiones de listas son una forma compacta de crear una lista a partir de una secuencia.

# cuadrados = [num**2 for num in range(1, 6)]

# significa: “para cada número del 1 al 5, calcula su cuadrado y guárdalo”. El resultado es [1, 4, 9, 16, 25], igual que el bucle tradicional de arriba.