#ULISES JIMENEZ ROMERO
# Desarrolla un programa que pida al usuario que ingrese letras y este le vaya indicando si son vocales o cosonantes. El programa
# debe terminar cuando el usuario ingrese un espacio.
# 
# Instrucción: Bucle while True, sale con break al ingresar un espacio. Convierte a minúscula.

# Vocales / No Vocales
while True:
    letra = input("Ingrese letra (espacio termina): ")
    if letra == " ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("Vocal")
    else:
        print("Consonante")

print("Programa finalizado")