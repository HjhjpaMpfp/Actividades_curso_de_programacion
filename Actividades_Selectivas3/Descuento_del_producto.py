#ULISES JIMENEZ ROMERO
# Escribe un programa que calcule el precio final de un producto después de aplicar un descuento basado en el precio original. El
# descuento se determina de la siguiente manera:
# 
# * Precio <= 100: Sin descuento
# * Precio > 100 y <= 200: 10% de descuento
# * Precio > 200 y <= 500: 20% de descuento
# * Precio > 500: 25% de descuento
# 
# Instrucción: Implementa el programa con las condiciones de descuento, pruébalo con precios 50, 150, 300, 600. Luego completa.

# Calcular precio con descuento
precio = float(input("Precio original: "))

if precio <= 100:
    descuento = 0
elif precio <= 200:
    descuento = 0.10
elif precio <= 500:
    descuento = 0.20
else:
    descuento = 0.25

precio_final = precio - (precio * descuento)
print("Precio con descuento:", precio_final)