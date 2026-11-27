
from elfo import Elfo
from hombre import Hombre
from class_error import FicheroVacioError

ElfoList = []
HumanList = []
suma_total = 0
numeros_sumados = 0
# archivo = 0 Por si el finally está peludo

try:
    archivo = open(
        "/workspaces/Estructuras-1/examen_protocolo/Personajes.txt",
        "r",
        encoding="utf-8",
    )
    # ruta_archivo = input("Introduce la ruta del fichero: ").strip()
    # archivo = open(ruta_archivo, "r", encoding="utf-8") Para pedir el archivo por pantalla
    for numero_linea, linea in enumerate(archivo, start=1):
        linea_limpia = linea.strip()
        if not linea_limpia:
            continue
        datos = [campo.strip() for campo in linea_limpia.split(",")]
        if len(datos) != 5:
            print(f"Aviso: Línea {numero_linea} hay un error de formato, ignorada")
            continue
        try:
            nombre = datos[0]
            nivel = int(datos[1])
            altura = float(datos[2])
            atributo = datos[3]
            naturaleza = datos[4].lower()

            if naturaleza == "inmortal":
                elfo = Elfo(nombre, nivel, altura, atributo)
                ElfoList.append(elfo)
                suma_total += nivel
                numeros_sumados += 1

            elif naturaleza == "mortal":
                edad = int(atributo)
                hombre = Hombre(nombre, nivel, altura, edad)
                HumanList.append(hombre)
                suma_total += (nivel + edad)
                numeros_sumados += 2
            else:
                print(
                    f"Aviso: línea {numero_linea} con naturaleza desconocida; "
                    "se ignora."
                )

        except ValueError as error:
            print(f"Aviso: datos inválidos en la línea {numero_linea}; " "se ignora.")

    if numeros_sumados == 0:
        raise FicheroVacioError

    print("Humanos:")
    for hombre in HumanList:
        print(f" - {hombre}")

    print("\nElfos:")
    for elfo in ElfoList:
        print(f" - {elfo}")

    print(f"\nSuma de niveles y edades humanas: {suma_total}")

except FileNotFoundError as error:
    print(f"Error: el fichero indicado no existe: {error}")

except PermissionError as error:
    print(f"Error: no tienes permiso para leer el fichero: {error}")

except OSError as error:
    print(f"Error de entrada/salida: {error}")

except FicheroVacioError:
    print("Error: el fichero está vacío o no contiene datos procesables.")

except KeyboardInterrupt:
    print("\nEjecución cancelada. ¡Hasta luego!")

finally:
    if archivo is not None and not archivo.closed:
        archivo.close()
        print("🔒 Acción de limpieza: El fichero se ha cerrado correctamente.")
    else:
        print(
            "🔒 Acción de limpieza: El flujo finalizó sin necesidad de cerrar ficheros abiertos."
        )

# Puedes usar el módulo estándar logging. Añade esto al principio de main.py, junto a los imports:

# import logging

# logging.basicConfig(
#     filename="errores.log",
#     level=logging.WARNING,
#     format="%(asctime)s %(levelname)s: %(message)s",
#     encoding="utf-8",
# )

# Luego, cuando una línea sea inválida, registra la advertencia y continúa:

# mensaje = f"Línea {numero_linea}: datos inválidos; se ignora."
# logging.warning(mensaje)
# print(mensaje)

# En los except, registra el error. Por ejemplo:

# except FileNotFoundError as error:
#     logging.error("No existe el fichero: %s", error)
#     print("Error: el fichero indicado no existe.")

# Haz lo mismo en los otros except con logging.error(...). El log se guardará en errores.log, normalmente en la carpeta desde la que ejecutas el programa. Registrar el error no detiene la ejecución; eso depende de que lo captures con except y continúes, como ya haces con los errores de línea.

# Como detalle aparte: en tu finally, inicializa archivo = None antes del try; así no dará otro error si el open() falla.