#ULISES JIMENEZ ROMERO
# Desarrolla un programa que le solicite una cantidad de numeros a ingresar al usuario. El usuario debera de ir ingresando los
# numeros y al final se debera de imprimir cuantos numeros son mayores que 0, menores que 0 e iguales a 0
# 
# Instrucción: Pide la cantidad de números, luego usa un bucle for. Al final muestra los conteos. Prueba con varios valores.

# Conteo de números
n = int(input("Cantidad de números a ingresar: "))
mayores = 0
menores = 0
iguales = 0

for i in range(n):
    num = int(input("Número: "))
    if num > 0:
        mayores += 1
    elif num < 0:
        menores += 1
    else:
        iguales += 1

print("Mayores a 0:", mayores)
print("Menores a 0:", menores)
print("Iguales a 0:", iguales)