#ULISES JIMENEZ ROMERO
# Escribe un programa que solicite al usuario ingresar un número entero positivo. Luego, el programa debe imprimir los cuadrados
# de todos los números desde 1 hasta ese número.
# 
# Instrucción: Muestra los cuadrados desde 1 hasta N. Usa emulación de do-while.ero.

# Secuencia de cuadrados
N = int(input("Número positivo: "))
i = 1

while True:
    print(i ** 2)
    i += 1
    if i > N:
        break

print("Secuencia de cuadrados hasta", N)