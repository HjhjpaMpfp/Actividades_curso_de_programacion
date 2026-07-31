#ULISES JIMENEZ ROMERO
# Desarrolla un programa que solicite al usuario ingresar un número entero positivo y luego imprima todos los números impares
# desde 1 hasta ese número.
# 
# Instrucción: Emula do-while (ejecuta al menos una vez). Muestra los impares desde 1 hasta N.

# Contador de números impares
N = int(input("Número positivo: "))
i = 1

while True:
    if i % 2 != 0:
        print(i, end=" ")
    i += 1
    if i > N:
        break

print("\nFin. Se mostraron los impares hasta", N)