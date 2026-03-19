import numpy as np
import math as mt

def balzano_problema1():
    a = 0.73
    b = 0.75
    error = 0.01
    Er = 1
    ## f(x) = f(x) = cos(x) - x
    i = 0

    ## Paso 0.0
    ## Esta formula sirve para saber cuantas iteraciones
    n = (np.log(b - a) - np.log(error)) / np.log(2)

    ## Paso 0
    funcionA = np.cos(a) - a
    funcionB = np.cos(b) - b
    print(f"Paso 0")
    print(f"Intervalo: [{a}, {b}]")
    print(f"Funcion A: {funcionA}, Funcion B: {funcionB}")
    print(f"Numero de iteraciones estimadas: {n}\n")
    if (funcionA * funcionB < 0):
        while (Er > error):
            print(f"Iteracion: {i}")
            Er = (b - a) / 2
            print(f"El error es: {Er}")
            ## Paso 1
            ## Se saca el punto medio para sacar los nuevos intervalos
            m = (a + b) / 2
            ## Se saca la funcion del punto medio para las validaciones
            funcionM = np.cos(m) - m
            ## Paso 2
            ## Si sale 0 es la raiz
            if (funcionA * funcionM == 0):
                print(f"La raiz es: {m}")
                break
            elif (funcionA * funcionM < 0):
                ## Si es negativo
                b = m
            else:
                ## Si es positivo
                a = m
            ## Paso 3
            i += 1
            print(f"Raiz es: {m}\n")
    else:
        print(f"Elija otro intervalo")


def balzano_problema2():
    a = 0.45
    b = 0.48
    error = 0.01
    Er = 1
    ## f(x) = f(x) = e^(3x) - 4
    i = 0

    ## Paso 0.0
    ## Esta formula sirve para saber cuantas iteraciones
    n = (np.log(b - a) - np.log(error)) / np.log(2)

    ## Paso 0
    funcionA = mt.exp(3 * a) - 4
    funcionB = mt.exp(3 * b) - 4
    print(f"Paso 0")
    print(f"Intervalo: [{a}, {b}]")
    print(f"Funcion A: {funcionA}, Funcion B: {funcionB}")
    print(f"Numero de iteraciones estimadas: {n}\n")
    if (funcionA * funcionB < 0):
        while (Er > error):
            print(f"Iteracion: {i}")
            Er = (b - a) / 2
            print(f"El error es: {Er}")
            ## Paso 1
            ## Se saca el punto medio para sacar los nuevos intervalos
            m = (a + b) / 2
            ## Se saca la funcion del punto medio para las validaciones
            funcionM = mt.exp(3 * m) - 4
            ## Paso 2
            ## Si sale 0 es la raiz
            if (funcionA * funcionM == 0):
                print(f"La raiz es: {m}")
                break
            elif (funcionA * funcionM < 0):
                ## Si es negativo
                b = m
            else:
                ## Si es positivo
                a = m
            ## Paso 3
            i += 1
            print(f"Raiz es: {m}\n")
    else:
        print(f"Elija otro intervalo")


def balzano_problema3():
    a = 1.5
    b = 1.55
    error = 0.01
    Er = 1
    ## f(x) = f(x) = x^3 - x - 2
    i = 0

    ## Paso 0.0
    ## Esta formula sirve para saber cuantas iteraciones
    n = (np.log(b - a) - np.log(error)) / np.log(2)

    ## Paso 0
    funcionA = a**(3) - a - 2
    funcionB = b**(3) - b - 2
    print(f"Paso 0")
    print(f"Intervalo: [{a}, {b}]")
    print(f"Funcion A: {funcionA}, Funcion B: {funcionB}")
    print(f"Numero de iteraciones estimadas: {n}\n")
    if (funcionA * funcionB < 0):
        while (Er > error):
            print(f"Iteracion: {i}")
            Er = (b - a) / 2
            print(f"El error es: {Er}")
            ## Paso 1
            ## Se saca el punto medio para sacar los nuevos intervalos
            m = (a + b) / 2
            ## Se saca la funcion del punto medio para las validaciones
            funcionM = m**(3) - m - 2
            ## Paso 2
            ## Si sale 0 es la raiz
            if (funcionA * funcionM == 0):
                print(f"La raiz es: {m}")
                break
            elif (funcionA * funcionM < 0):
                ## Si es negativo
                b = m
            else:
                ## Si es positivo
                a = m
            ## Paso 3
            i += 1
            print(f"Raiz es: {m}\n")
    else:
        print(f"Elija otro intervalo")


def balzano_problema4():
    a = 6.5
    b = 6.7
    error = 0.01
    Er = 1
    ## f(x) = f(x) = -0.4x^2 + 2.3x + 2.2
    i = 0

    ## Paso 0.0
    ## Esta formula sirve para saber cuantas iteraciones
    n = (np.log(b - a) - np.log(error)) / np.log(2)

    ## Paso 0
    funcionA = -0.4*a**(2) + 2.3*a + 2.2
    funcionB = -0.4*b**(2) + 2.3*b + 2.2
    print(f"Paso 0")
    print(f"Intervalo: [{a}, {b}]")
    print(f"Funcion A: {funcionA}, Funcion B: {funcionB}")
    print(f"Numero de iteraciones estimadas: {n}\n")
    if (funcionA * funcionB < 0):
        while (Er > error):
            print(f"Iteracion: {i}")
            Er = (b - a) / 2
            print(f"El error es: {Er}")
            ## Paso 1
            ## Se saca el punto medio para sacar los nuevos intervalos
            m = (a + b) / 2
            ## Se saca la funcion del punto medio para las validaciones
            funcionM = -0.4*m**(2) + 2.3*m + 2.2
            ## Paso 2
            ## Si sale 0 es la raiz
            if (funcionA * funcionM == 0):
                print(f"La raiz es: {m}")
                break
            elif (funcionA * funcionM < 0):
                ## Si es negativo
                b = m
            else:
                ## Si es positivo
                a = m
            ## Paso 3
            i += 1
            print(f"Raiz es: {m}\n")
    else:
        print(f"Elija otro intervalo")

def main():
    print("Problema 1")
    print("f(x) = cos(x) - x")
    balzano_problema1()
    print("\nProblema 2")
    print("f(x) = e^(3x) - 4")
    balzano_problema2()
    print("\nProblema 3")
    print("f(x) = x^3 - x - 2")
    balzano_problema3()
    print("\nProblema 4")
    print("f(x) = -0.4x^2 + 2.3x + 2.2")
    balzano_problema4()

main()      
