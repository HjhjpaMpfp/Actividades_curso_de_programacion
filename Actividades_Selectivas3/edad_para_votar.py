#ULISES JIMENEZ ROMERO
# Escribe un programa que verifique si una persona es elegible para votar. La edad mínima para votar es de 18 años.
# Instrucción: Escribe el programa completo, pruébalo con edades como 17, 18, 25, luego arrastra.

# Verificar edad
edad = int(input("¿Cuál es tu edad? "))
if edad >= 18:
    print("Sí puede votar")
else:
    print("No puede votar")