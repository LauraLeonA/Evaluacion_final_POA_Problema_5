# Problema 5
# Estudiante: Laura Valentina León Araque
# Grupo: 213022_1024
# Programa: Ingeniería Multimedia

LIMITE_HORAS = 40 

def calcular_jornada(horas_diarias):
    total = 0
    for horas in horas_diarias:  # estructura repetitiva: acumula las horas
        total = total + horas

    if total > LIMITE_HORAS:  # estructura de control: clasifica la jornada
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

def mostrar_informe(matriz):
    print("-" * 52)
    print(" Informe de sus horas trabajadas - semana")
    print("-" * 52)
    print(f"{'Recurso':<12}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 52)

    for fila in matriz:  
        nombre = fila[0]
        horas_diarias = fila[1:]  # lunes a viernes
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre:<12}{total:>12}   {clasificacion}")

    print("-" * 52)

def main():
    # Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz = [
        ["Ana",    8, 9, 8, 8, 9],  
        ["Luis",   8, 8, 8, 8, 8],  
        ["Marta",  9, 9, 9, 8, 8],  
        ["Carlos", 7, 8, 8, 7, 8],  
    ]

    mostrar_informe(matriz)

if __name__ == "__main__":
    main()