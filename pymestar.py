
"""
PymeStar - Análisis de rendimiento de publicaciones de Instagram para PYMES
Proyecto ABPro - Etapa 1 - INACAP
Herramientas centrales: FUNCIONES y MATRICES (listas bidimensionales)

Rendimiento = Likes + Comentarios + Compartidos
"""

import matplotlib.pyplot as plt   # Única biblioteca externa (para el gráfico)

# ============================================================
# SECCIÓN 1: CONSTANTES
# ============================================================

CANTIDAD_PUBLICACIONES = 20       # Cantidad de publicaciones a registrar

# Posición de cada dato dentro de una fila de la matriz (columnas)
COL_NOMBRE = 0
COL_LIKES = 1
COL_COMENTARIOS = 2
COL_COMPARTIDOS = 3
COL_VISUALIZACIONES = 4           # 0 significa "no se dispone de este dato"
COL_RENDIMIENTO = 5               # Se calcula: likes + comentarios + compartidos

ARCHIVO_GRAFICO = "grafico_pymestar.png"


# ============================================================
# SECCIÓN 2: FUNCIONES DE INGRESO Y VALIDACIÓN
# ============================================================

def leer_entero_positivo(mensaje, permitir_vacio=False):
    """
    Pide un número entero positivo (0 o más) y repite la pregunta
    hasta que el usuario escriba un valor válido.
    Si permitir_vacio es True, presionar Enter devuelve 0 ("sin dato").
    """
    while True:
        texto = input(mensaje).strip()

        if texto == "" and permitir_vacio:
            return 0

        if texto.isdigit():           # isdigit() es True solo si son dígitos 0-9
            return int(texto)

        print("  ✗ Dato inválido. Ingrese un número entero positivo (sin letras, "
              "decimales ni negativos).")


def leer_nombre(mensaje):
    """Pide un nombre o descripción y no acepta texto vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  ✗ El nombre no puede estar vacío.")


def recortar_texto(texto, largo_maximo):
    """Acorta un texto largo agregando '...' para que quepa en la tabla/gráfico."""
    if len(texto) > largo_maximo:
        return texto[:largo_maximo - 3] + "..."
    return texto


# ============================================================
# SECCIÓN 3: FUNCIONES PRINCIPALES (REQUISITOS C.1 a C.6)
# ============================================================

# ---- C.1 Registrar publicaciones --------------------------------------
def registrar_publicaciones(matriz):
    """
    Registra publicaciones hasta completar CANTIDAD_PUBLICACIONES (20).
    Cada publicación se guarda como una FILA de la matriz:
        [nombre, likes, comentarios, compartidos, visualizaciones, rendimiento]
    Si ya había datos, continúa desde la primera publicación libre.
    Escribiendo 'fin' como nombre se detiene el registro (datos parciales).
    """
    if len(matriz) >= CANTIDAD_PUBLICACIONES:
        print("\nYa están registradas las %d publicaciones." % CANTIDAD_PUBLICACIONES)
        respuesta = input("¿Desea borrar todo y volver a registrar? (s/n): ").strip().lower()
        if respuesta != "s":
            return
        matriz.clear()

    print("\n=== REGISTRO DE PUBLICACIONES ===")
    print("(Escriba 'fin' como nombre para detener el registro)")

    while len(matriz) < CANTIDAD_PUBLICACIONES:
        numero = len(matriz) + 1
        print("\n--- Publicación %d de %d ---" % (numero, CANTIDAD_PUBLICACIONES))

        nombre = leer_nombre("Nombre o descripción: ")
        if nombre.lower() == "fin":
            break

        likes = leer_entero_positivo("Cantidad de likes: ")
        comentarios = leer_entero_positivo("Cantidad de comentarios: ")
        compartidos = leer_entero_positivo("Cantidad de compartidos: ")
        visualizaciones = leer_entero_positivo(
            "Visualizaciones (Enter si no tiene el dato): ", permitir_vacio=True)

        # La columna de rendimiento parte en 0 y se calcula después
        matriz.append([nombre, likes, comentarios, compartidos, visualizaciones, 0])

    calcular_interacciones(matriz)
    print("\n✔ Registro finalizado: %d publicación(es) guardada(s)." % len(matriz))


# ---- C.2 Calcular las interacciones totales ---------------------------
def calcular_interacciones(matriz):
    """
    Calcula el rendimiento de cada publicación:
        Rendimiento = Likes + Comentarios + Compartidos
    y lo guarda en la última columna de cada fila.
    """
    for fila in matriz:
        fila[COL_RENDIMIENTO] = (fila[COL_LIKES]
                                 + fila[COL_COMENTARIOS]
                                 + fila[COL_COMPARTIDOS])


# ---- C.3 Identificar la publicación con mayor rendimiento -------------
def obtener_mejores(matriz):
    """
    Devuelve una lista con las filas que tienen el mayor rendimiento.
    (Es una lista por si hay empate entre varias publicaciones.)
    """
    calcular_interacciones(matriz)
    mayor = matriz[0][COL_RENDIMIENTO]
    for fila in matriz:
        if fila[COL_RENDIMIENTO] > mayor:
            mayor = fila[COL_RENDIMIENTO]

    mejores = []
    for fila in matriz:
        if fila[COL_RENDIMIENTO] == mayor:
            mejores.append(fila)
    return mejores


def mostrar_mejor_publicacion(matriz):
    """Muestra en pantalla la(s) publicación(es) más exitosa(s) y sus datos."""
    mejores = obtener_mejores(matriz)

    print("\n=== PUBLICACIÓN CON MEJOR RENDIMIENTO ===")
    if len(mejores) > 1:
        print("(Hay un empate entre %d publicaciones)" % len(mejores))

    for fila in mejores:
        print("\n★ %s" % fila[COL_NOMBRE])
        print("   Likes:           %d" % fila[COL_LIKES])
        print("   Comentarios:     %d" % fila[COL_COMENTARIOS])
        print("   Compartidos:     %d" % fila[COL_COMPARTIDOS])
        if fila[COL_VISUALIZACIONES] > 0:
            print("   Visualizaciones: %d" % fila[COL_VISUALIZACIONES])
        else:
            print("   Visualizaciones: sin dato")
        print("   RENDIMIENTO TOTAL: %d interacciones" % fila[COL_RENDIMIENTO])


# ---- C.4 Mostrar todas las publicaciones ------------------------------
def imprimir_tabla(filas, con_posicion=False):
    """
    Imprime una matriz (o parte de ella) como tabla ordenada.
    Si con_posicion es True, la primera columna es el puesto (ranking);
    si no, es el número de registro.
    """
    titulo_primera = "Puesto" if con_posicion else "N°"
    print("\n%-6s %-28s %7s %11s %11s %8s %11s"
          % (titulo_primera, "Publicación", "Likes", "Comentarios",
             "Compartidos", "Visual.", "RENDIMIENTO"))
    print("-" * 90)

    contador = 1
    for fila in filas:
        if fila[COL_VISUALIZACIONES] > 0:
            visual = str(fila[COL_VISUALIZACIONES])
        else:
            visual = "-"
        print("%-6d %-28s %7d %11d %11d %8s %11d"
              % (contador, recortar_texto(fila[COL_NOMBRE], 28),
                 fila[COL_LIKES], fila[COL_COMENTARIOS], fila[COL_COMPARTIDOS],
                 visual, fila[COL_RENDIMIENTO]))
        contador += 1


def mostrar_publicaciones(matriz):
    """Muestra todas las publicaciones en el orden en que fueron ingresadas."""
    calcular_interacciones(matriz)
    print("\n=== TODAS LAS PUBLICACIONES (orden de ingreso) ===")
    imprimir_tabla(matriz)


# ---- C.5 Comparar los resultados --------------------------------------
def ordenar_por_rendimiento(matriz):
    """
    Devuelve una COPIA de la matriz ordenada de mayor a menor rendimiento.
    No modifica la matriz original, así se conserva el orden de ingreso.
    Usa el método de burbuja (ordenamiento clásico de primer año).
    """
    calcular_interacciones(matriz)
    ordenada = matriz[:]              # Copia de la lista de filas
    n = len(ordenada)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ordenada[j][COL_RENDIMIENTO] < ordenada[j + 1][COL_RENDIMIENTO]:
                # Intercambia las filas si están en orden incorrecto
                ordenada[j], ordenada[j + 1] = ordenada[j + 1], ordenada[j]
    return ordenada


def comparar_resultados(matriz):
    """Muestra el ranking de publicaciones, de mayor a menor rendimiento."""
    ordenada = ordenar_por_rendimiento(matriz)

    print("\n=== COMPARACIÓN: RANKING DE RENDIMIENTO (mayor a menor) ===")
    imprimir_tabla(ordenada, con_posicion=True)

    mejor = ordenada[0]
    peor = ordenada[-1]
    diferencia = mejor[COL_RENDIMIENTO] - peor[COL_RENDIMIENTO]
    print("\nMejor: %s (%d)" % (mejor[COL_NOMBRE], mejor[COL_RENDIMIENTO]))
    print("Peor:  %s (%d)" % (peor[COL_NOMBRE], peor[COL_RENDIMIENTO]))
    print("Diferencia entre la mejor y la peor: %d interacciones" % diferencia)


# ---- C.6 Resumen estadístico ------------------------------------------
def sumar_columna(matriz, columna):
    """Suma todos los valores de una columna de la matriz."""
    total = 0
    for fila in matriz:
        total += fila[columna]
    return total


def mostrar_estadisticas(matriz):
    """Muestra totales, promedios y datos generales de las publicaciones."""
    calcular_interacciones(matriz)
    cantidad = len(matriz)

    total_likes = sumar_columna(matriz, COL_LIKES)
    total_comentarios = sumar_columna(matriz, COL_COMENTARIOS)
    total_compartidos = sumar_columna(matriz, COL_COMPARTIDOS)
    total_interacciones = sumar_columna(matriz, COL_RENDIMIENTO)
    promedio = total_interacciones / cantidad

    print("\n=== ESTADÍSTICAS GENERALES ===")
    print("Publicaciones registradas:      %d" % cantidad)
    print("Total de likes:                 %d" % total_likes)
    print("Total de comentarios:           %d" % total_comentarios)
    print("Total de compartidos:           %d" % total_compartidos)
    print("TOTAL DE INTERACCIONES:         %d" % total_interacciones)
    print("PROMEDIO DE INTERACCIONES:      %.2f por publicación" % promedio)
    print("Promedio de likes:              %.2f" % (total_likes / cantidad))
    print("Promedio de comentarios:        %.2f" % (total_comentarios / cantidad))
    print("Promedio de compartidos:        %.2f" % (total_compartidos / cantidad))

    # Publicaciones sobre el promedio
    sobre_promedio = 0
    for fila in matriz:
        if fila[COL_RENDIMIENTO] > promedio:
            sobre_promedio += 1
    print("Publicaciones sobre el promedio: %d de %d" % (sobre_promedio, cantidad))

    # Tipo de interacción más frecuente
    if total_likes >= total_comentarios and total_likes >= total_compartidos:
        dominante = "likes"
    elif total_comentarios >= total_compartidos:
        dominante = "comentarios"
    else:
        dominante = "compartidos"
    print("Interacción más frecuente:      %s" % dominante)

    # Porcentaje de interacción sobre visualizaciones (solo si hay datos)
    suma_interac = 0
    suma_visual = 0
    for fila in matriz:
        if fila[COL_VISUALIZACIONES] > 0:
            suma_interac += fila[COL_RENDIMIENTO]
            suma_visual += fila[COL_VISUALIZACIONES]
    if suma_visual > 0:
        print("Interacciones / visualizaciones: %.2f %% (solo publicaciones con dato)"
              % (suma_interac / suma_visual * 100))
    else:
        print("Interacciones / visualizaciones: sin datos de visualizaciones")

    mejor = obtener_mejores(matriz)[0]
    print("Publicación más exitosa:        %s (%d)"
          % (mejor[COL_NOMBRE], mejor[COL_RENDIMIENTO]))


# ============================================================
# SECCIÓN 4: GRÁFICO (REQUISITO E)
# ============================================================

def generar_grafico(matriz):
    """
    Genera un gráfico de barras horizontales con las interacciones totales
    de todas las publicaciones, ordenadas de mayor a menor.
    La mejor publicación se destaca en otro color.
    El gráfico se guarda como imagen PNG y además se intenta mostrar en pantalla.
    """
    ordenada = ordenar_por_rendimiento(matriz)
    mayor = ordenada[0][COL_RENDIMIENTO]

    # Listas que usará Matplotlib, sacadas de la matriz
    etiquetas = []
    valores = []
    colores = []
    for fila in ordenada:
        # Cada barra se identifica con su nombre (recortado si es muy largo)
        etiquetas.append(recortar_texto(fila[COL_NOMBRE], 30))
        valores.append(fila[COL_RENDIMIENTO])
        if fila[COL_RENDIMIENTO] == mayor:
            colores.append("#f5a623")      # Naranjo: la(s) más exitosa(s)
        else:
            colores.append("#4a90d9")      # Azul: el resto

    altura = max(4, len(etiquetas) * 0.4 + 1.5)
    figura, ejes = plt.subplots(figsize=(11, altura))

    posiciones = range(len(etiquetas))
    barras = ejes.barh(posiciones, valores, color=colores)

    ejes.set_yticks(list(posiciones))
    ejes.set_yticklabels(etiquetas)
    ejes.invert_yaxis()                    # La mejor queda arriba
    ejes.set_xlabel("Interacciones totales (likes + comentarios + compartidos)")
    ejes.set_title("PymeStar - Rendimiento de publicaciones (%d)" % len(etiquetas))
    ejes.set_xlim(0, mayor * 1.12 if mayor > 0 else 1)

    # Escribe el valor al final de cada barra
    for barra, valor in zip(barras, valores):
        ejes.text(valor + mayor * 0.01, barra.get_y() + barra.get_height() / 2,
                  str(valor), va="center", fontsize=9)

    figura.tight_layout()
    figura.savefig(ARCHIVO_GRAFICO, dpi=120)
    print("\n✔ Gráfico guardado como '%s' (naranjo = mejor rendimiento)."
          % ARCHIVO_GRAFICO)

    try:
        plt.show()                         # Abre la ventana del gráfico
    except Exception:
        print("  (No se pudo abrir la ventana; revise el archivo PNG.)")
    plt.close(figura)


# ============================================================
# SECCIÓN 5: MENÚ Y PROGRAMA PRINCIPAL
# ============================================================

def mostrar_menu():
    """Imprime las opciones del menú."""
    print("\n" + "=" * 52)
    print("        PYMESTAR - Rendimiento en Instagram")
    print("=" * 52)
    print("1. Registrar publicaciones")
    print("2. Mostrar todas las publicaciones")
    print("3. Calcular interacciones de cada publicación")
    print("4. Comparar rendimiento de publicaciones")
    print("5. Mostrar la publicación con mejor rendimiento")
    print("6. Mostrar estadísticas generales")
    print("7. Generar gráfico de rendimiento")
    print("8. Salir del programa")
    print("=" * 52)


def hay_datos(matriz):
    """Verifica que exista al menos una publicación antes de analizar."""
    if len(matriz) == 0:
        print("\n⚠ Primero debe registrar publicaciones (opción 1).")
        return False
    return True


def mostrar_interacciones(matriz):
    """Opción 3: calcula y muestra las interacciones de cada publicación."""
    calcular_interacciones(matriz)
    print("\n=== INTERACCIONES POR PUBLICACIÓN ===")
    print("(Rendimiento = Likes + Comentarios + Compartidos)\n")
    for fila in matriz:
        print("%-28s %d + %d + %d = %d"
              % (recortar_texto(fila[COL_NOMBRE], 28), fila[COL_LIKES],
                 fila[COL_COMENTARIOS], fila[COL_COMPARTIDOS],
                 fila[COL_RENDIMIENTO]))


def main():
    """Función principal: repite el menú hasta que el usuario elige salir."""
    # LA MATRIZ: cada fila = una publicación, cada columna = un dato
    matriz_publicaciones = []
    opcion = ""

    print("¡Bienvenido a PymeStar!")

    try:
        while opcion != "8":
            mostrar_menu()
            opcion = input("Elija una opción (1-8): ").strip()

            if opcion == "1":
                registrar_publicaciones(matriz_publicaciones)
            elif opcion == "2":
                if hay_datos(matriz_publicaciones):
                    mostrar_publicaciones(matriz_publicaciones)
            elif opcion == "3":
                if hay_datos(matriz_publicaciones):
                    mostrar_interacciones(matriz_publicaciones)
            elif opcion == "4":
                if hay_datos(matriz_publicaciones):
                    comparar_resultados(matriz_publicaciones)
            elif opcion == "5":
                if hay_datos(matriz_publicaciones):
                    mostrar_mejor_publicacion(matriz_publicaciones)
            elif opcion == "6":
                if hay_datos(matriz_publicaciones):
                    mostrar_estadisticas(matriz_publicaciones)
            elif opcion == "7":
                if hay_datos(matriz_publicaciones):
                    generar_grafico(matriz_publicaciones)
            elif opcion == "8":
                print("\n¡Gracias por usar PymeStar! Hasta pronto.")
            else:
                print("\n✗ Opción inválida. Elija un número del 1 al 8.")
    except (EOFError, KeyboardInterrupt):
        # Evita que el programa muestre errores si se cierra la entrada (Ctrl+C / Ctrl+D)
        print("\n\nPrograma finalizado.")


if __name__ == "__main__":
    main()
