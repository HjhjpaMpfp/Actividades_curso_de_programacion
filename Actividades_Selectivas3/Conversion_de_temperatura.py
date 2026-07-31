#ULISES JIMENEZ ROMERO
# Escribe un programa que convierta una temperatura dada en grados Celsius a Fahrenheit o Kelvin, según la elección del usuario.
# Indicaciones:
# 1. Pedirle al usuario que ingrese la temperatura en grados Celsius.
# 2. Mostrar un menú con opciones para convertir a Fahrenheit o Kelvin.
# 3. Usar switch para realizar la conversión seleccionada.
# 4. Imprime la temperatura convertida.
# 
# Instrucción: Programa el convertidor con match-case. Prueba con Celsius 0, 100, -40. Luego completa.

# Convertidor de tempetura
celsius = float(input("Temperatura en °C: "))
print("1. Fahrenheit\n2. Kelvin")
opcion = int(input("Elige opción: "))

match opcion:
    case 1:
        resultado = celsius * 9/5 + 32
        unidad = "°F"
    case 2:
        resultado = celsius + 273.15
        unidad = "K"
    case _:
        resultado = None
        print("Opción inválida")

if resultado is not None:
    print("Convertido:", resultado, unidad)