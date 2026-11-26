# PymeStar

Programa en Python que ayuda a los dueños de pequeñas y medianas empresas (PYMES) que usan Instagram a identificar **qué publicaciones generan más interacción**.

Proyecto ABPro (Etapa 1) - INACAP.

## Integrantes

- Damary Belén Meneses Cortés - Analista Programador
- Josefa Melissa Barahona Astete - Analista Programador
- Antonella Jasmín Muñoz Díaz - Ingeniería en Informática

## Problema

Los dueños de PYMES pueden ver los likes, comentarios y compartidos de sus publicaciones, pero les cuesta organizarlos y compararlos para saber cuáles rinden mejor. PymeStar organiza esos datos en una matriz, calcula el rendimiento de cada publicación y muestra cuál fue la más exitosa.

## Qué hace

- Registra hasta **20 publicaciones** (nombre, likes, comentarios, compartidos y visualizaciones opcionales).
- Valida que los números sean enteros positivos, para que el programa no se cierre por errores de ingreso.
- Calcula el rendimiento de cada publicación.
- Muestra la tabla completa, el ranking de mayor a menor y la mejor publicación.
- Entrega estadísticas generales (totales, promedios, interacción más frecuente).
- Genera un gráfico de barras con las 20 publicaciones.

## Cálculo del rendimiento

```
Rendimiento = Likes + Comentarios + Compartidos
```

## Herramientas aplicadas

- **Matrices:** los datos se guardan en una lista de listas. Cada fila es una publicación y cada columna es un dato.
- **Funciones:** cada tarea (registrar, calcular, comparar, mostrar estadísticas, graficar) está en una función independiente.

## Requisitos

- Python 3
- Matplotlib

## Instalación y ejecución

```
python -m pip install matplotlib
python pymestar.py
```

Si `python` no funciona en tu computador, prueba con `python3`.

## Menú del programa

| Opción | Acción |
| --- | --- |
| 1 | Registrar publicaciones |
| 2 | Mostrar todas las publicaciones |
| 3 | Calcular interacciones de cada publicación |
| 4 | Comparar rendimiento de publicaciones |
| 5 | Mostrar la publicación con mejor rendimiento |
| 6 | Mostrar estadísticas generales |
| 7 | Generar gráfico de rendimiento |
| 8 | Salir del programa |

El menú se repite hasta que el usuario elige la opción 8.

## Notas de uso

- Si tienes menos de 20 publicaciones, escribe `fin` en el campo "Nombre o descripción" para detener el registro.
- Las visualizaciones son opcionales: presiona Enter si no tienes el dato.
- El gráfico se guarda como `grafico_pymestar.png` en la carpeta donde ejecutes el programa.

## Estructura del proyecto

```
pymestar/
├── pymestar.py            # Programa completo
├── grafico_pymestar.png   # Gráfico de ejemplo
└── README.md
```

## Ejemplo de resultado

Con 20 publicaciones de prueba, el programa mostró:

- Mejor publicación: "Reel receta", con 450 + 90 + 200 = 740 interacciones.
- Total de interacciones: 6.548.
- Promedio: 327,40 por publicación.

Los datos del ejemplo son ficticios.
