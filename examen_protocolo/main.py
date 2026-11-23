from personaje import Personajes
from elfo import Elfo
from hombre import Hombre

ElfoList = []
HumanList = []

try:
    archivo = open("/workspaces/Estructuras-1/examen_protocolo/Personajes.txt", "r", encoding="utf-8")
    contenido = archivo.read()
    for numero_linea,linea in enumerate (archivo, start=1):
        linea_limpia = linea.strip()
        if not linea_limpia:
            continue
        datos = [campo.strip() for campo in linea_limpia.split(",")]
        if len(datos)!=5:
            print(f"Aviso: Línea {numero_linea} hay un error de formato, ignorada")
            continue
        try:
            nombre = datos[0]
            nivel = int(datos[1])
            altura = float(datos[2])
            atributo = datos[3]
            naturaleza = datos[4].lower
            if naturaleza == "inmortal":
                elfo = Elfo(nombre,nivel,altura,atributo)
                ElfoList.append(elfo)
            elif naturaleza == "mortal":
                hombre = Hombre(nombre,nivel,altura,atributo)
                HumanList.append(hombre)
        
            
        except ValueError as error:
            print(f"❌ Error: Hay un error en la atribución de datos")
       
            for elfo in ElfoList:
                        print(f" - {elfo}")
            for hombre in HumanList:
                        print(f" - {hombre}")

except FileNotFoundError as error:
    print(f"❌ Error: El archivo no fue encontrado. {error}")
except ValueError as error:
    print(f"❌ Error: Hay líneas con datos corruptos {error} ")
finally:
    if archivo is not None and not archivo.closed:
        archivo.close()
        print("🔒 Acción de limpieza: El fichero se ha cerrado correctamente.")
    else:
        print(
            "🔒 Acción de limpieza: El flujo finalizó sin necesidad de cerrar ficheros abiertos."
        )
