# =============================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Inventario
# Estudiante: Sharik Gabriela Reyes Laverde
# =============================================================================

# Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["A01", "Teclado", 5, 10],
    ["A02", "Mouse", 15, 10],
    ["A03", "Monitor", 2, 5],
    ["A04", "Impresora", 8, 8],
    ["A05", "Memoria USB", 20, 15]
]

def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor que el mínimo, calcula la diferencia.
    Si es mayor o igual, la cantidad a pedir es 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def generar_reporte_inventario(matriz):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=========================================")
    print("   REPORTE DE REABASTECIMIENTO")
    print("=========================================")
    
    # Estructura de repetición para recorrer la matriz
    for articulo in matriz:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamado a la función
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        
        # Salida formateada
        print(f"Artículo: {nombre:<15} | Cantidad a pedir: {cantidad_pedir}")

# Bloque principal de ejecución
if __name__ == "__main__":
    generar_reporte_inventario(INVENTARIO)
