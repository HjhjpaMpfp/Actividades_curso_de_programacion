#ULISES JIMENEZ ROMERO
# Desarrolla un programa que genere un número aleatorio entre 1 y 100. El usuario debe adivinar el número, y el programa debe
# indicar si la suposición es demasiado alta o demasiado baja hasta que el usuario adivine el número correcto.
# 
# Instrucción: Genera un aleatorio entre 1 y 100. Emula do-while con while True y break. Prueba hasta acertar.

# Adivinar numero
import random
secreto = random.randint(1, 100)

while True:
    intento = int(input("Adivina (1-100): "))
    if intento < secreto:
        print("Demasiado bajo")
    elif intento > secreto:
        print("Demasiado alto")
    else:
        print("¡Correcto! Era", secreto)
        break

print("Juego terminado. El número era", secreto)