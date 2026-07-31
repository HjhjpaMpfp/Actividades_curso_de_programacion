#ULISES JIMENEZ ROMERO
# Desarrolla un programa que cuente cuántas veces aparece la letra 'a' en una palabra ingresada por el usuario
# Instrucción: Convierte a minúsculas para contar tanto 'a' mayúscula como minúscula. Prueba con "Algoritmo", "casa", "AAaa".

# Contar letras a
palabra = input("Ingrese una palabra: ").lower()
contador = 0

for letra in palabra:
    if letra == 'a':
        contador += 1

print("La letra 'a' aparece", contador, "veces")