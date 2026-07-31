#ULISES JIMENEZ ROMERO
# Escribe un programa que evalúe una calificación numérica y asigne una letra (A, B, C, D, F) basada en los siguientes rangos:
# * 90-100: A
# * 80-89: B
# * 70-79: C
# * 60-69: D
# * Menos de 60: F
# 
# Instrucción: Escribe el programa, pruébalo con notas como 95, 85, 75, 65, 55. Luego completa.

# Clasificación de Calificaciones
nota = float(input("Ingrese calificación (0-100): "))

if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"

print("La calificación es:", letra)