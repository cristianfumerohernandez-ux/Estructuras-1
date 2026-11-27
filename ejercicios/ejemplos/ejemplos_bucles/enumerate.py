tasks = ["Comprar leche", "Dormir", "Hacer Tarea"]
for index, task in enumerate(tasks,start=1):
    print(f"{index}.{task}")
    
    # enumerate() recorre una colección y te da el número de posición y el elemento en cada vuelta. En enumerate.py, start=1 hace que las posiciones empiecen en 1:
        
    #     1.Comprar leche
    #     2.Dormir
    #     3.Hacer Tarea
        
    # Sin start=1, empezaría desde 0.