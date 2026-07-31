#ULISES JIMENEZ ROMERO
# Escribe un programa que solicite al usuario ingresar números positivos uno por uno. La entrada del programa debe terminar
# cuando el usuario ingrese un número negativo. Al final, el programa debe calcular y mostrar la media de los números positivos
# ingresados.
# 
# Instrucción: Suma positivos, cuenta, termina al ingresar negativo. Evita división por cero.

# Media de numeros positivos
suma = 0
contador = 0

while True:
    num = float(input("Número positivo (negativo sale): "))
    if num < 0:
        break
    if num > 0:
        suma += num
        contador += 1

if contador > 0:
    media = suma / contador
    print("Media:", media)
else:
    print("No se ingresaron positivos")