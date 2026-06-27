import numpy as np

"""
Este módulo contiene los algoritmos de resolución de Sudokus, implementados de manera modular y desacoplada.
Funciones principales:
1. es_valido_en_grafo: Verifica si un número puede colocarse en una celda específica sin violar las restricciones del Sudoku.
2. buscar_celda_vacia_secuencial: Encuentra la siguiente celda vacía de manera secuencial (fila por fila).
3. algoritmo_backtracking_estandar: Implementa el algoritmo de backtracking puro para resolver el Sudoku.
4. buscar_celda_mrv: Implementa la heurística voraz de "Minimum Remaining Values" para seleccionar la celda con menos candidatos.
5. algoritmo_backtracking_voraz: Combina backtracking con la heurística voraz para optimizar la búsqueda de soluciones.

Cada función está diseñada para operar directamente sobre la matriz de datos del Sudoku y actualizar métricas de rendimiento
 en la interfaz de usuario a través del contexto de la aplicación. 

"""

def es_valido_en_grafo(tablero_datos, fila, col, num):
    """
    Verifica las restricciones de adyacencia del Grafo de Restricciones (Sección 2.3).
    Valida si 'num' puede ir en (fila, col) sin contar la celda misma.
    """
    # 1. Restricción de Fila (Horizontal)
    for c in range(9):
        if c != col and tablero_datos[fila, c] == num:
            return False
            
    # 2. Restricción de Columna (Vertical)
    for f in range(9):
        if f != fila and tablero_datos[f, col] == num:
            return False
            
    # 3. Restricción de Subcuadrante 3x3
    ini_fila, ini_col = 3 * (fila // 3), 3 * (col // 3)
    for f in range(ini_fila, ini_fila + 3):
        for c in range(ini_col, ini_col + 3):
            if (f != fila or c != col) and tablero_datos[f, c] == num:
                return False
                
    return True

def buscar_celda_vacia_secuencial(tablero_datos):
    """Busca la siguiente celda con valor 0 de forma secuencial (Fila por Fila)."""
    for fila in range(9):
        for col in range(9):
            if tablero_datos[fila, col] == 0:
                return fila, col
    return None

def algoritmo_backtracking_estandar(app_context):
    """
    Algoritmo de Backtracking Puro.
    Recibe 'app_context' para leer/escribir la matriz y actualizar los contadores de la UI.
    """
    celda = buscar_celda_vacia_secuencial(app_context.tablero_datos)
    if not celda:
        return True  # Solución encontrada

    fila, col = celda
    app_context.nodos_explorados += 1  # Incrementa métrica en el objeto principal

    for num in range(1, 10):
        if es_valido_en_grafo(app_context.tablero_datos, fila, col, num):
            app_context.tablero_datos[fila, col] = num

            # Recursión
            if algoritmo_backtracking_estandar(app_context):
                return True

            # Poda y Retroceso
            app_context.tablero_datos[fila, col] = 0
            app_context.retrocesos += 1

    return False

def buscar_celda_mrv(tablero_datos):
    """
    Técnica Voraz: Busca la celda vacía con la menor cantidad de candidatos 
    válidos (Minimum Remaining Values - MRV).
    """
    mejor_celda = None
    min_candidatos = 10  # Inicializamos con un valor mayor al máximo posible (9)

    for fila in range(9):
        for col in range(9):
            if tablero_datos[fila, col] == 0:
                # Contamos cuántos números del 1 al 9 son válidos en esta celda
                contador_candidatos = 0
                for num in range(1, 10):
                    if es_valido_en_grafo(tablero_datos, fila, col, num):
                        contador_candidatos += 1
                
                # Si encontramos una celda con menos opciones, la priorizamos (Voraz)
                if contador_candidatos < min_candidatos:
                    min_candidatos = contador_candidatos
                    mejor_celda = (fila, col)
                    
                # Optimización extrema: Si una celda tiene 0 o 1 candidato, no buscamos más
                if min_candidatos <= 1:
                    return mejor_celda

    return mejor_celda

def algoritmo_backtracking_voraz(app_context):
    """
    Algoritmo de Backtracking optimizado mediante Heurística Voraz (MRV).
    """
    # SELECCIÓN VORAZ DE LA CELDA
    celda = buscar_celda_mrv(app_context.tablero_datos)
    if not celda:
        return True  # Solución encontrada

    fila, col = celda
    app_context.nodos_explorados += 1

    for num in range(1, 10):
        if es_valido_en_grafo(app_context.tablero_datos, fila, col, num):
            app_context.tablero_datos[fila, col] = num

            if algoritmo_backtracking_voraz(app_context):
                return True

            app_context.tablero_datos[fila, col] = 0
            app_context.retrocesos += 1

    return False


def algoritmo_fuerza_bruta(app_context):
    """
    Algoritmo de Fuerza Bruta Experimental (Sección 4.2.2 del informe).
    Recorre e intenta resolver probando combinaciones exhaustivas.
    """
    # Utiliza la misma búsqueda secuencial que el backtracking estándar
    celda = buscar_celda_vacia_secuencial(app_context.tablero_datos)
    if not celda:
        return True  # Tablero lleno (Solución tentativa)

    fila, col = celda
    app_context.nodos_explorados += 1  # Contador de estados visitados

    # Probar exhaustivamente los dígitos del 1 al 9
    for num in range(1, 10):
        # En fuerza bruta, asignamos el número directamente
        app_context.tablero_datos[fila, col] = num

        # Validamos la matriz completa POSTERIOR a la asignación
        if es_valido_en_grafo(app_context.tablero_datos, fila, col, num):
            # Si pasa el filtro momentáneo, continúa a la siguiente celda vacía
            if algoritmo_fuerza_bruta(app_context):
                return True

        # Si no funciona o la recursión falla, limpiamos y registramos el retroceso
        app_context.tablero_datos[fila, col] = 0
        app_context.retrocesos += 1

    return False