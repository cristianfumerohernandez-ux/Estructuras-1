class Personajes:
    def __init__(self,nombre,nivel,altura):
        self.nombre = nombre
        self.nivel = nivel
        self.altura = altura
    def subir_nivel(self):
        self.nivel +=1
        print(f"{self.nombre} ha subido al nivel {self.nivel}")
    def __str__(self):
        return(f"Nombre: {self.nombre}; Nivel {self.nivel}; Altura {self.altura}")
    