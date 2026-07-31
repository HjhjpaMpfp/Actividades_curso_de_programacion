#ULISES JIMENEZ ROMERO
# Escribe un programa que determine la estación del año basándose en un número de mes ingresado por el usuario.
# 
# Indicaciones:
# 1. Pedirle al usuario que ingrese un número de mes (1-12).
# 2. Usar switch para determinar la estación del año.
# 3. Imprime la estación correspondiente.
# 
# Instrucción: Usa la estructura match-case (Python 3.10+). Prueba con meses 1, 3, 6, 9, 12. Luego completa.

# Estaciones del año
mes = int(input("Número de mes (1-12): "))

match mes:
    case 12 | 1 | 2:
        estacion = "Invierno"
    case 3 | 4 | 5:
        estacion = "Primavera"
    case 6 | 7 | 8:
        estacion = "Verano"
    case 9 | 10 | 11:
        estacion = "Otoño"
    case _:
        estacion = "Mes inválido"
        
print("Estación:", estacion)