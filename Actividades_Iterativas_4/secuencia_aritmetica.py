#ULISES JIMENEZ ROMERO
# Escribe un programa que genere una secuencia aritmética hasta un número máximo proporcionado por el usuario. En una
# secuencia aritmética, cada número se obtiene sumando una constante (la diferencia) al número anterior. El usuario debe ingresar
# el primer número de la secuencia, la diferencia entre los números, y el número máximo hasta el cual la secuencia debe continuar.
# 
# Instrucción: Pide primer término, diferencia y límite. Muestra la secuencia mientras el número <= límite. Usa do-while.

# Secuencia aritmetica
inicio = int(input("Primer número: "))
diferencia = int(input("Diferencia: "))
limite = int(input("Límite máximo: "))

num = inicio
while True:
    print(num, end=" ")
    num += diferencia
    if num > limite:
        break

print("\nSecuencia aritmética desde", inicio, "hasta", limite)