class Humano:
    def ejecutar_tarea(self, tarea, prioridad, **kwargs):
        print(f"[Humano] Intentando '{tarea}' con prioridad {prioridad}.")
        if hasattr(super(), 'ejecutar_tarea'):
            super().ejecutar_tarea(tarea, prioridad, **kwargs)

class Robot:
    def ejecutar_tarea(self, tarea, prioridad, **kwargs):
        print(f"[Robot] Procesando '{tarea}' a nivel {prioridad}. {kwargs}")

class Cyborg(Humano, Robot):
    def ejecutar_tarea(self, tarea, prioridad, **kwargs):
        print(f"[Cyborg] Iniciando directiva principal...")
        
        print("\n--- Ejecución vía super() (MRO) ---")
        super().ejecutar_tarea(tarea, prioridad, **kwargs)
        
        print("\n--- Ejecuciones Explícitas Aisladas ---")
        Humano.ejecutar_tarea(self, tarea, prioridad) 
        Robot.ejecutar_tarea(self, tarea, prioridad)

terminator = Cyborg()
terminator.ejecutar_tarea("Proteger a John Connor", 1)

print("\n--- Cadena MRO de la clase Cyborg ---")
print([cls.__name__ for cls in Cyborg.mro()])

# **kwargs permite que una función reciba argumentos adicionales con nombre y los guarde en un diccionario. El nombre kwargs es convencional; lo importante es **.

# En mro_KWARGS.py, la llamada actual:
    
#     terminator.ejecutar_tarea("Proteger a John Connor", 1)
    
# no pasa argumentos adicionales, así que kwargs queda vacío: {}.
# Si llamaras así:
    
#     terminator.ejecutar_tarea(
#     "Proteger a John Connor",
#     1,
#     modo="sigiloso",
# )
# entonces kwargs contendría {"modo": "sigiloso"}. Al escribir **kwargs en la llamada a super(), ese diccionario se reenvía al siguiente método de la cadena MRO. En este ejemplo, Robot lo acepta, pero no lo usa.