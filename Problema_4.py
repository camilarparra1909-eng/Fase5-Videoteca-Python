# Fundamentos de Programación - 213022
# Fase 5 - Problema 4: Videoteca digital
# Ejemplo de solución para revisar y sustentar

# Matriz: título, año de lanzamiento, calificación y género.
# Los datos son ilustrativos para las pruebas del programa.
videoteca = [
    ["Aventura espacial", 2021, 9.0, "Ciencia ficción"],
    ["La última misión", 2023, 8.5, "Acción"],
    ["Un nuevo comienzo", 2018, 9.2, "Drama"],
    ["El misterio del bosque", 2022, 7.5, "Suspenso"],
    ["Un viaje inesperado", 2020, 8.0, "Aventura"],
    ["Amigos para siempre", 2019, 7.0, "Comedia"],
    ["El mundo del mañana", 2024, 9.1, "Ciencia ficción"]
]

# Criterios establecidos para seleccionar los títulos.
CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2020

# Función que cuenta los títulos que cumplen ambas condiciones.
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0
    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
    return contador

# Programa principal.
if __name__ == "__main__":
    total = contar_titulos(videoteca, CALIFICACION_MINIMA, ANIO_LIMITE)
    print("VIDEOTECA DIGITAL")
    print("Calificación mínima:", CALIFICACION_MINIMA)
    print("Año límite:", ANIO_LIMITE)
    print("Total de títulos que cumplen ambos criterios:", total)
