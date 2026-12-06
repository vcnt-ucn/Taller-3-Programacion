# CONSTANTES

MAX_JUGADORES = 50
MAX_PARTIDAS = 20

# ENTRADA Y VALIDACIÓN

def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            texto = input(mensaje).strip()
            numero = int(texto)
        except ValueError:
            print("Error: debe ingresar un número entero.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print("Error: el número debe estar entre", minimo, "y", maximo)

# LECTURA DEL ARCHIVO

def leer_torneo(nombre_archivo, nombres, plataformas, modos, posiciones):
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    primera = archivo.readline().strip()
    if primera != "":
        campos = primera.split(",")
        for modo in campos:
            modos.append(modo)
    if len(modos) > MAX_PARTIDAS:
        archivo.close()
        return f"El archivo supera el máximo de {MAX_PARTIDAS} partidas."
    cantidad = len(modos)
    for linea in archivo:
        linea = linea.strip()
        if linea == "":
            continue
        campos = linea.split(",")
        if len(campos) != 2 + cantidad:
            archivo.close()
            return "Una línea de jugador tiene una cantidad de campos incorrecta."
        fila = []
        for k in range(2, len(campos)):
            try:
                valor = int(campos[k])
            except ValueError:
                archivo.close()
                return "Hay una posición no numérica en el archivo."
            if valor < 1 or valor > 100:
                archivo.close()
                return "Hay una posición fuera del rango 1 a 100."
            fila.append(valor)
        nombres.append(campos[0])
        plataformas.append(campos[1])
        posiciones.append(fila)
        if len(nombres) > MAX_JUGADORES:
            archivo.close()
            return f"El archivo supera el máximo de {MAX_JUGADORES} jugadores."
    archivo.close()
    return ""

# OPCIONES DEL MENÚ

def anular_partida():
    pass

def tabla_general():
    pass

def detalle_jugador():
    pass

def partida_mas_dificil():
    pass

def guardar_y_salir():
    pass

# PROGRAMA PRINCIPAL

def main():
    organizador = input("Nombre del organizador: ")
    nombres = []
    plataformas = []
    modos = []
    posiciones = []
    error = leer_torneo("torneo.txt", nombres, plataformas, modos, posiciones)
    if error != "":
        print("Error:", error)
        return
    print("Bienvenido/a,", organizador)
    opcion = 0
    while opcion != 5:
        print()
        print("1. Anular partida")
        print("2. Tabla general")
        print("3. Detalle de un jugador")
        print("4. Partida más difícil")
        print("5. Guardar y salir")
        opcion = pedir_entero("Opción: ", 1, 5)
        print()
        if opcion == 1:
            anular_partida()
        elif opcion == 2:
            tabla_general()
        elif opcion == 3:
            detalle_jugador()
        elif opcion == 4:
            partida_mas_dificil()
        else:
            guardar_y_salir()
            print("Hasta pronto,", organizador)
main()