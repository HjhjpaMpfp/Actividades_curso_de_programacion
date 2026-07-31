#ULISES JIMENEZ ROMERO
# Escribe un programa que funcione como una calculadora básica. El programa debe mostrar un menú con las opciones de sumar,
# restar, multiplicar y dividir. Después de que el usuario seleccione una opción y realice la operación, se le debe preguntar si desea
# continuar o salir.
# 
# Instrucción: Bucle principal con menú, usa match-case. Pregunta si continuar. Prueba varias operaciones.

# Calculadora Básica
while True:
    print("1.Suma 2.Resta 3.Multiplicación 4.División 5.Salir")
    op = int(input("Opción: "))
    
    if op == 5:
        break
        
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))
    
    match op:
        case 1:
            print(a + b)
        case 2:
            print(a - b)
        case 3:
            print(a * b)
        case 4:
            if b != 0:
                print(a / b)
            else:
                print("Error: división por cero")
                
    resp = input("¿Desea continuar? (s/n): ").lower()
    if resp == 'n':
        break