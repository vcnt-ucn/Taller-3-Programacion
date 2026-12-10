# CONSTANTES

MAX_JUGADORES = 50
MAX_PARTIDAS = 20

# SUBPROGRAMAS DE CÁLCULO REUTILIZABLES

def puntos_por_posicion(posicion):
    if posicion == 1:
        return 10
    if posicion <= 5:
        return 7
    if posicion <= 15:
        return 4
    return 1

def puntos_en_rango(posiciones_jugador, inicio, fin):
    total = 0
    for j in range(inicio, fin):
        total += puntos_por_posicion(posiciones_jugador[j])
    return total

def puntos_totales(posiciones_jugador):
    return puntos_en_rango(posiciones_jugador, 0, len(posiciones_jugador))

def contar_victorias(posiciones_jugador):
    victorias = 0
    for pos in posiciones_jugador:
        if pos == 1:
            victorias += 1
    return victorias

def mejor_racha(posiciones_jugador):
    mejor = 0
    actual = 0
    for pos in posiciones_jugador:
        if pos <= 5:
            actual += 1
            if actual > mejor:
                mejor = actual
        else:
            actual = 0
    return mejor

def mejoro(posiciones_jugador):
    n = len(posiciones_jugador)
    mitad = n // 2
    primera = puntos_en_rango(posiciones_jugador, 0, mitad)
    segunda = puntos_en_rango(posiciones_jugador, n - mitad, n)
    return segunda > primera

def ordenar_jugadores(puntos, victorias):
    orden = []
    for i in range(len(puntos)):
        orden.append(i)
    for i in range(len(orden) - 1):
        mejor = i
        for k in range(i + 1, len(orden)):
            a = orden[k]
            b = orden[mejor]
            if puntos[a] > puntos[b] or (puntos[a] == puntos[b] and victorias[a] > victorias[b]):
                mejor = k
        auxiliar = orden[i]
        orden[i] = orden[mejor]
        orden[mejor] = auxiliar
    return orden

def calcular_tabla(posiciones):
    puntos = []
    victorias = []
    for fila in posiciones:
        puntos.append(puntos_totales(fila))
        victorias.append(contar_victorias(fila))
    orden = ordenar_jugadores(puntos, victorias)
    return orden, puntos, victorias

def texto_victorias(cantidad):
    if cantidad == 1:
        return "1 victoria"
    return f"{cantidad} victorias"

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

def leer_torneo(nombres, plataformas, modos, posiciones):
    archivo = open("torneo.txt", "r", encoding="utf-8")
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

def anular_partida(): # Felipe
    pass

def tabla_general(nombres, modos, posiciones): # Vicente
    if len(modos) == 0:
        print("No hay partidas registradas")
        return
    orden, puntos, victorias = calcular_tabla(posiciones)
    for lugar in range(len(orden)):
        i = orden[lugar]
        print(f"{lugar + 1}. {nombres[i]}, {puntos[i]} puntos, {texto_victorias(victorias[i])}")

def detalle_jugador(nombres, modos, posiciones): # Vicente
    if len(modos) == 0:
        print("No hay partidas registradas")
        return
    buscado = input("Nombre del jugador: ").strip()
    indice = -1
    for i in range(len(nombres)):
        if nombres[i] == buscado:
            indice = i
    if indice == -1:
        print("El jugador no está inscrito en el torneo")
        return
    fila = posiciones[indice]
    for j in range(len(modos)):
        print(f"Partida {j + 1} ({modos[j]}): posición {fila[j]}, - {puntos_por_posicion(fila[j])} puntos")
    print("Puntos totales:", puntos_totales(fila))
    print("Victorias:", contar_victorias(fila))
    print("Mejor racha entre los cinco primeros:", mejor_racha(fila))
    if len(modos) < 2:
        print("Mejora: no se evalúa con menos de dos partidas")
    elif mejoro(fila):
        print("Mejoró durante el torneo: sí")
    else:
        print("Mejoró durante el torneo: no")

def partida_mas_dificil(): # Felipe
    pass

def guardar_y_salir(nombres, plataformas, modos, posiciones): # Vicente
    archivo = open("torneo.txt", "w", encoding="utf-8")
    linea_modos = ""
    for j in range(len(modos)):
        if j > 0:
            linea_modos += ","
        linea_modos += modos[j]
    archivo.write(linea_modos + "\n")
    for i in range(len(nombres)):
        linea = nombres[i] + "," + plataformas[i]
        for pos in posiciones[i]:
            linea += "," + str(pos)
        archivo.write(linea + "\n")
    archivo.close()
    orden, puntos, victorias = calcular_tabla(posiciones)
    tabla = open("tabla.txt", "w", encoding="utf-8")
    for lugar in range(len(orden)):
        i = orden[lugar]
        tabla.write(f"{lugar + 1},{nombres[i]},{puntos[i]},{victorias[i]}\n")
    tabla.close()

# PROGRAMA PRINCIPAL

def main():
    organizador = input("Nombre del organizador: ")
    nombres = []
    plataformas = []
    modos = []
    posiciones = []
    error = leer_torneo(nombres, plataformas, modos, posiciones)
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
            tabla_general(nombres, modos, posiciones)
        elif opcion == 3:
            detalle_jugador(nombres, modos, posiciones)
        elif opcion == 4:
            partida_mas_dificil()
        else:
            guardar_y_salir(nombres, plataformas, modos, posiciones)
            print("Hasta pronto,", organizador)
main()