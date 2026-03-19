import numpy as np;
import math as mt;
## Puedo usar con math el ** para exponentes

def newton_raphson_problema1():
    print("Problema 1")
    print("f(x) = cos(x) - x")
    ## f(x) = cos(x) - x
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = 0
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 1e-8):
        funcion = np.cos(x_actual) - x_actual
        derivada = -np.sin(x_actual) - 1
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")


def newton_raphson_problema2():
    print("\nProblema 2")
    print("f(x) = e^(3x) - 4")
    ## f(x) = e^(3x) - 4
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = 0
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 1e-8):
        funcion = mt.exp(3 * x_actual) - 4
        derivada = 3 * mt.exp(3 * x_actual)
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")


def newton_raphson_problema3():
    print("\nProblema 3")
    print("f(x) = x^3 - x - 2")
    ## f(x) = x^3 - x - 2
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = 0
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 1e-8):
        funcion = x_actual**(3) - x_actual - 2
        derivada = 3*x_actual**(2) - 1
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")


def newton_raphson_problema4():
    print("\nProblema 4")
    print("f(x) = -0.4x^2 + 2.3x + 2.2")
    ## f(x) = -0.4x^2 + 2.3x + 2.2
    ## Necesito un error mas grande que 0 y puede ser 1
    error = 1
    ## Valor de x0
    x_actual = 0
    # Para contar las iteraciones
    n = 0
    ## Mientras que el error sea grande puede dar comienzo al este
    while (error > 1e-8):
        funcion = -0.4*x_actual**(2) + 2.3*x_actual + 2.2
        derivada = -2*0.4*x_actual + 2.3
        x_siguiente = x_actual - (funcion/derivada)
        error = abs((x_siguiente - x_actual)/x_siguiente)
        x_actual = x_siguiente
        print(f"Iteracion: {n}, x_actual: {x_actual}, error: {error}")
        n += 1

    print(f"La raiz es: {x_actual}")

def main():
    ## No se te olviden los paratensis
    newton_raphson_problema1()
    newton_raphson_problema2()
    newton_raphson_problema3()
    newton_raphson_problema4()

main()