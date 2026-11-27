from personaje import Personajes
class Elfo(Personajes):
    TIPOS_ELFO = {"SILVANO", "BOSQUE", "LUZ", "OSCURO"}
    def __init__(self,nombre,nivel,altura, tipo_elfo):
        if tipo_elfo not in self.TIPOS_ELFO:
            raise ValueError (f"Error, elfo equivocado")
        super().__init__(nombre,nivel,altura)
        self.tipo_elfo = tipo_elfo
        
    
    def __str__(self):
        return super().__str__() + f" TipoElfo: {self.tipo_elfo}"