import numpy as np;
import math as mt;

def newton_raphson_problema1():
    ## f(x) = sin(x) - 0.5x
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = mt.pi/2
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 0.005):
        funcion = np.sin(x_actual) - 0.5 * (x_actual)
        derivada = np.cos(x_actual) - 0.5
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")

def newton_raphson_problema2():
    ## f(x) = e^(-x) - x
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = 0
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 0.01):
        funcion = mt.exp(-x_actual) - x_actual
        derivada = -mt.exp(-x_actual) - 1
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")

def main():
    ## No se te olviden los paratensis
    print("Problema 1")
    print("f(x) = sin(x) - 0.5x")
    newton_raphson_problema1()
    print("\nProblema 2")
    print("f(x) = e^(-x) - x")
    newton_raphson_problema2()

main()