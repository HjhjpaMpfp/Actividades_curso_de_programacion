#ULISES JIMENEZ ROMERO
# Desarrolla un programa que solicite al usuario ingresar un número entero y luego cuente cuántos dígitos tiene el número.
# Instrucción: Maneja números negativos y el caso especial del 0. Usa while. Prueba con 12345, 0, -7.

# Contador de digitos
num = int(input("Número entero: "))

if num == 0:
    digitos = 1
else:
    digitos = 0
    if num < 0:
        num = abs(num)
    while num != 0:
        num //= 10
        digitos += 1

print("El número tiene", digitos, "dígitos")