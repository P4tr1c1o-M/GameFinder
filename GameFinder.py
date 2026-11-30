# Bibliotecas
import os

"""Listas de catologo de plataformas, generos y dificultades"""

plataformas = ["Xbox", "Playstation", "Nintendo", "PC"]

generos = ["Accion", "Aventura", "RPG", 
    "Mundo Abierto", "Deportes", "Simulacion"]

dificultades = ["Facil", "Medio", "Dificil"]


def leer_archivo(archivo):
    """
    (archivos)
    Lee un archivo
    Recibe: nombre del archivo
    Devuelve: Lista con lineas del archivo
    """
    f = open(archivo, "r")
    lineas = f.readlines()
    f.close()
    return lineas


def crea_matriz_videojuegos(archivo):
    """
    (archivos de texto, ciclos, condicionales, listas anidadas)
    Crea matriz desde un archivo
    Recibe: nombre del archivo
    Devuelve: matriz con datos
    """
    videojuegos = []

    lineas = leer_archivo(archivo)
    
    for linea in lineas:
        if "\n" in linea:
            linea = linea.strip("\n")
        linea = linea.split(", ")
        linea[4] = int(linea[4])
        videojuegos.append(linea)

    return videojuegos


def obtener_parametro(parametro, pregunta):
    """
    (ciclos anidados, condicionales) 
    Pide un parametro al usuario
    Recibe: lista de parametros, pregunta del input
    Devuelve: opcion en lista
    """
    while True:
        criterio = input(pregunta)
        for opcion in parametro:
            if criterio.lower() == opcion.lower():
                return opcion


def obtener_dificultad(dificultades, pregunta):
    """
    (ciclos, condicionales)
    Pide dificultad deseada
    Recibe: dificultades, pregunta
    Devuelve: dificultad
    """
    while True:
        dificultad = input(
            pregunta
        ).capitalize()

        if dificultad in dificultades:
            return dificultad


def obtener_duracion(pregunta):
    """
    (ciclos, condicionales)
    Pide duración deseada en un rango maximo de 800 horas
    Recibe: pregunta del input
    Devuelve: duracion del usuario
    """
    duracion = int(input(
        pregunta
    ))
    while True:
        if (duracion <= 0 or duracion > 800):
                duracion = int(input(
                    "Dame un valor correcto para la duración: "
                    ))
        else:
            return duracion


def obtener_semanas():
    """
    (ciclos, condicionales)
    Pregunta el numero de semanas y confirma que sea mayor que 0
    Devuelve: semanas
    """
    semanas = int(input(
        "¿En cuantas semanas quieres terminarlo? "
        ))

    while True:
        if semanas <= 0:
            semanas = int(input(
                "Dame un valor correcto para semanas"
                ))
        else:
            return semanas


def horas_por_semana(duracion, semanas):
    """
    (operadores)
    Calcula las horas invertidas por semana
    Recibe: duracion, semanas
    Devuelve: horas por semana
    """
    horas_por_semana = duracion / semanas
    horas_por_semana = round(horas_por_semana, 2)
    return horas_por_semana


def suma_puntos(plataforma, genero, dificultad, 
    duracion, videojuegos):
    """ 
    (condicionales anidados, ciclos, operadores, listas, listas anidadas)
    Función para sumar puntos y obtener los juegos recomendados
    Recibe: plataforma, genero, dificultad, duracion, matriz de videojuegos
    Devuelve: juegos recomendados, duracion de los juegos
    """
    mejor_puntaje = 0
    recomendados = []
    duracion_juego = []

    for i in range(len(videojuegos)):
        puntaje = 0

        if plataforma == videojuegos[i][2]:
            puntaje = puntaje + 3

            if genero == videojuegos[i][1]:
                puntaje = puntaje + 3

            if dificultad == videojuegos[i][3]:
                puntaje = puntaje + 2

            if duracion >= videojuegos[i][4]:
                puntaje = puntaje + 2
        
        if puntaje > mejor_puntaje:
            recomendados = [videojuegos[i][0]]
            duracion_juego = [videojuegos[i][4]]
            mejor_puntaje = puntaje

        elif puntaje == mejor_puntaje and puntaje > 0:
            recomendados.append(videojuegos[i][0])
            duracion_juego.append(videojuegos[i][4])

    return recomendados, duracion_juego


def preparar_datos(juegos_recomendados, semanas):
    """
    (condicionales, listas anidadas, strings, ciclos)
    Prepara los datos para mostrar en consola en un string
    Recibe: Matriz de juegos recomendados, semanas del usuario
    Devuelve: string con el resultado de la consulta
    y horas por semana que se deben invertir
    """
    juego = ""
    horas = ""
    resultado = "Tus videojuegos recomendados son:\n"

    if len(juegos_recomendados[0]) >= 2:
        juego = "\n".join(juegos_recomendados[0])
        horas = (
            "\n".join(str(x) for x in juegos_recomendados[1])
        )

    else:
        juego = (
            " ".join(juegos_recomendados[0])
        )

        for i in juegos_recomendados[1]:
            horas = "".join(str(i))

    if len(juegos_recomendados[0]) >= 2:
        for i in range(len(juegos_recomendados[0])):
            resultado = resultado + (
                juego.split("\n")[i] + " - " +
                horas.split("\n")[i] + " horas" + " " + "(" +
                str((horas_por_semana(juegos_recomendados[1][i], semanas)))
                + " " + "horas por semana" + ")\n"
                )
    else:
        resultado = (
            resultado + juego + " - " + horas + " horas" + " " + "(" +
            str((horas_por_semana(juegos_recomendados[1][0], semanas)))
            + " horas por semana" + ")\n"  
            )

    return resultado


def escribir_archivo(archivo, texto, forma):
    """
    (archivos, bibliotecas)
    Escribe en un archivo
    Recibe: nobre del archivo en el que se va escribir, 
    El texto que se va escribir en el archivo
    """
    ruta = os.path.join(os.getcwd(), archivo)

    f = open(ruta, forma)
    f.write(texto)
    f.close()


def ciclo_de_repeticion(funcion, pregunta):
    """
    (ciclos)
    Ciclo para realizar las consultas que quiera el usuario
    Recibe: funcion a repetir, pregunta del input
    """
    respuesta = "si"
    while respuesta == "si":
        funcion()
        respuesta = input(
            pregunta
            ).capitalize().lower()


def consulta():
    """
    (condicionales, bibliotecas)
    Llamado de funciones para realizar una consulta
    Pregunta si quiere guardar la consulta en el historial
    """

    videojuegos = crea_matriz_videojuegos("Juegos.txt")
    
    plataforma = obtener_parametro(plataformas, 
        "¿Juegas en PlayStation, Nintendo, Xbox o PC? "
        )
    
    genero = obtener_parametro(generos, 
        "¿Qué género te gustaria probar? "
        "(Accion, Aventura, RPG, "
        "Mundo Abierto, Deportes o Simulacion) "
        )
    
    dificultad = obtener_dificultad(dificultades, 
        "¿Qué nivel de dificultad te gustaría? "
        "¿Facil, Medio, Dificil? "
        )
    
    duracion = obtener_duracion(
        "¿Aproximadamente cuantó tiempo quieres dedicarle (horas)? " 
        "(Solo numero entero) "
        )

    semanas = obtener_semanas()
    
    juegos_recomendados = (
        suma_puntos(plataforma, genero, dificultad, duracion, videojuegos)
        )

    resultado = preparar_datos(juegos_recomendados, semanas)

    print(resultado)

    respuesta = input(
        "¿Deseas guardar tu historial? (si/no) "
        ).capitalize().lower()
    
    if respuesta == "si":
        nombre = input("¿Cual es tu nombre? ")
        texto = nombre + "\n" + resultado + "\n"

        if os.path.exists("Historial.txt"):
            escribir_archivo("Historial.txt", texto, "a")
        else:
            escribir_archivo("Historial.txt", texto, "w")
        print("¡Historial guardado!\n")


def obtener_juego():
    """
    (strings)
    Obtiene el juego que dicta el usuario
    Devuelve: string con datos del juego
    """
    plataforma = obtener_parametro(plataformas, 
        "¿De que plataforma es tu juego? "
        "¿PlayStation, Nintendo, Xbox o PC? "
        )
    genero = obtener_parametro(generos, 
        "¿De que genero es tu juego? "
        "(Accion, Aventura, RPG, "
        "Mundo Abierto, Deportes o Simulacion) "
        )
    dificultad = obtener_dificultad(dificultades, 
        "¿Qué dificultad tiene tu juego? "
        "¿Facil, Medio, Dificil? "
        )
    duracion = str(
        obtener_duracion(
        "¿Cual es la duración de tu juego en horas? "
        "(ingresa solo numero entero) "
        ))

    nombre = input("¿Cual es el nombre del Juego? ")
    juego = [nombre, genero, plataforma, dificultad, duracion]
    texto = ", ".join(juego)
    texto = "\n" + texto
    return texto


def juego_nuevo():
    """Llamado de funciones para agregar un juego nuevo"""
    texto = obtener_juego()
    escribir_archivo("Juegos.txt", texto, "a")
    print("¡Juego guardado con exito!\n")


def main():
    """
    (condicionales, ciclos, bibliotecas)
    Menu de GameFinder y llamado de funciones
    """
    print("Bienvenido a GameFinder selecciona una opción")
    print("Opción 1: Hacer una consulta")
    print("Opción 2: Agregar un juego a GameFinder")
    print("Opción 3: Ver historial")
    
    opcion = int(input(
        "Seleciona una opción del 1 al 3 (solo el numero): "
        ))

    if opcion == 1:
        ciclo_de_repeticion(consulta, 
            "¿Quieres hacer otra consulta? (si/no) "
            )

    elif opcion == 2:
        ciclo_de_repeticion(juego_nuevo, 
            "¿Deseas agregar otro juego? (si/no) "
            )

    elif opcion == 3:
        if os.path.exists("Historial.txt"):
            historial = leer_archivo("Historial.txt")
            for linea in historial:
                print(linea, end="")

        else:
            print("No hay historial guardado")
            print("Usa GameFinder para crear uno")

    else:
        print("Opción no valida\n")


ciclo_de_repeticion(main, 
    "¿Deseas volver al menu principal? (si/no) "
    )

print("\nGracias por utilizar GameFinder :)")