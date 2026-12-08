# =============================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por un equipo
# Estudiante: Sharik Gabriela Reyes Laverde
# =============================================================================

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
EQUIPO = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 5],
    ["Marta", 8, 8, 8, 8, 8],
    ["Carlos", 10, 10, 8, 8, 6]
]

def calcular_y_clasificar(horas_semana):
    """
    Calcula la suma total de horas y clasifica la jornada.
    Si es mayor a 40, es Sobretiempo. Si no, es Horario estándar.
    """
    total_horas = sum(horas_semana)
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return total_horas, clasificacion

def generar_reporte_equipo(matriz):
    """
    Recorre la matriz e imprime el reporte de cada recurso.
    """
    print("=========================================")
    print("   REPORTE DE HORAS SEMANALES")
    print("=========================================")
    
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:] # Toma los valores numéricos desde el índice 1 hasta el final
        
        # Llamado a la función
        total, clasificacion = calcular_y_clasificar(horas)
        
        print(f"Recurso: {nombre:<10} | Total Horas: {total} | Clasificación: {clasificacion}")

if __name__ == "__main__":
    generar_reporte_equipo(EQUIPO)