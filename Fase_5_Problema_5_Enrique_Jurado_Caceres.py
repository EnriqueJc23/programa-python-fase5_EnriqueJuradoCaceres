print("Enrique Jurado Caceres")
print("ing en IA y ciencia de datos")
print("Código Fuente: autoría propia")



# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
HORAS_EQUIPO = [
    ["Persona 1", 8, 9, 6, 9, 8],
    ["Persona 2", 9, 11, 7, 8,9],
    ["Persona 3", 6, 9, 5, 6, 8],
    ["Persona 4", 11, 10, 7, 9, 7],
    ]

def evaluar_jornada(horas_semana):
    """Calcula el total de horas semanales y clasifica la jornada."""
    total_horas = 0

    for hora in horas_semana:
        total_horas += hora
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def generar_reporte(matriz):
    """Recorre la matriz, evalúa cada recurso y devuelve los resultados."""
    reporte = []
    for recurso in matriz:
        nombre = recurso[0]          # Saca el nombre (posición 0)
        solo_horas = recurso[1:]     # Saca solo los números (de lunes a viernes)
        
        # Aquí llamamos a tu primera función
        total, jornada = evaluar_jornada(solo_horas)
        
        # Guardamos el resultado ordenado en la lista
        reporte.append([nombre, total, jornada])
    return reporte

resultados = generar_reporte(HORAS_EQUIPO)

for fila in resultados:
    print(f"Recurso: {fila[0]} | Total horas: {fila[1]} | Clasificación: {fila[2]}")
