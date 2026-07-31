#ULISES JIMENEZ ROMERO
# Escribe un programa que calcule la nota final de un estudiante en una materia, basándose en tres notas: parciales, proyecto y
# examen final. El programa debe pedir al usuario que ingrese estas tres notas y luego calcular la nota final usando los siguientes
# pesos:
# 
# * Parciales: 40%
# * Proyecto: 30%
# * Examen final: 30%
# 
# Las condiciones son las siguientes:
# 
# * El usuario debe ingresar las 3 calificaciones
# * El rango de las calificaciones debe de ser de 0 a 100
# * Se debe de calcular la calificacion final usando los porcentajes indicados
# * Imprimir el promedio final
# 
# Instrucción: Antes de arrastrar, implementa este programa completo en tu editor. Agrega una validación que rechace notas
# fuera del rango 0-100. Prueba con diferentes valores. Luego, en Moodle, completa los espacios.

# Calculadora de nota final con validación de rango
parcial = float(input("Nota parciales (0-100): "))
proyecto = float(input("Nota proyecto (0-100): "))
examen = float(input("Nota examen final (0-100): "))

if (parcial < 0 or parcial > 100) or (proyecto < 0 or proyecto > 100) or (examen < 0 or examen > 100):
    print("Error: las notas deben estar entre 0 y 100")
else:
    calificacion_final = (parcial * 0.4) + (proyecto * 0.3) + (examen * 0.3)
    print("Calificación final:", calificacion_final)