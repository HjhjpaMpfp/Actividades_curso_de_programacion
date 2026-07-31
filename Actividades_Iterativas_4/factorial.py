#ULISES JIMENEZ ROMERO
# Desarrolla un programa que calcule el factorial de un numero ingresado por el usuario e imprima el resultado.
# Instrucción: Implementa el programa completo con validación para números negativos. Prueba con 0, 5, 7. Luego completa.

# Factorial
num = int(input("Número para factorial: "))
factorial = 1

if num < 0:
    print("Factorial no definido para negativos")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("El factorial de", num, "es:", factorial)