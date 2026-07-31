#ULISES JIMENEZ ROMERO
# Escribe un programa que permita al usuario ingresar el nombre de un artista, una película, serie o algo de su preferencia y le brinde
# información sobre lo que eligió; se debera agregar por lo menos 5 casos.
# 
# Instrucción: El programa debe convertir la entrada a minúsculas para comparar. Agrega al menos 5 casos. Prueba con diferentes
# nombres. Luego completa.

# Brindar información
consulta = input("Ingrese nombre de artista, película o serie: ").lower()

match consulta:
    case "inception":
        info = "Película de ciencia ficción dirigida por Christopher Nolan."
    case "beatles":
        info = "Banda británica de rock formada en 1960."
    case "rick and morty":
        info = "Serie animada de comedia y ciencia ficción."
    case "stranger things":
        info = "Serie de terror y ciencia ficción de Netflix."
    case "avengers":
        info = "Película de superhéroes del MCU."
    case _:
        info = "No se encontró información."

print("Información:", info)