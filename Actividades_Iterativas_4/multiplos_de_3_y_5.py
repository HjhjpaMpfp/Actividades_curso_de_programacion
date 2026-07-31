#ULISES JIMENEZ ROMERO
# Desarrolla un programa que imprima todos los números entre 1 y 100 que sean divisibles tanto por 3 como por 5.
# Instrucción: Muestra los números entre 1 y 100 que son divisible por 3 y por 5. Usa for y and.

# Multiplos de 3 y 5
print("Números divisibles por 3 y 5 (1-100):")
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i, end=" ")
print()  # salto de línea final