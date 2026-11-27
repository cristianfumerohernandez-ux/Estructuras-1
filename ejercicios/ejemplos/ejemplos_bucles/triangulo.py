# Triangulo rentangulo de asteriscos
for i in range(1,6):
    for j in range(i,6):
        print("* ", end="")
    print(" ")
        
        # En triangulo.py, el bucle exterior controla las filas y el interior imprime los asteriscos de cada fila.
        
        # * * * * *
        # * * * *
        # * * *
        # * *
        # *
        
        # como j recorre desde i hasta antes de 6, cada fila tiene un asterisco menos:
        
        # end="" mantiene los asteriscos de una fila en la misma línea; el print(" ") final pasa a la siguiente.