import pandas as pd

"""
Este script genera un subconjunto del dataset original de Sudoku (sudoku.csv) que contiene 650 MB de datos.
El subconjunto resultante (sudoku_subset.csv) contendrá únicamente las primeras 20 instancias, 
preservando la integridad de los datos y evitando problemas de lectura de ceros iniciales.
Se recomienda ejecutar este script antes de iniciar la aplicación principal para asegurar que el dataset reducido esté disponible

Tener en cuenta que se debe tener el archivo original 'sudoku.csv' en la misma carpeta que este script para que funcione correctamente.
El dataset no estará dentro de la carpeta del proyecto por motivos de tamaño, por lo que se debe descargar manualmente
 desde Kaggle y colocarlo en la misma carpeta que este script.
"""

# 1. Rutas de los archivos
ORIGINAL_DATASET = "sudoku.csv"  # Nombre exacto del archivo original descargado de Kaggle
SUBSET_DESTINO = "sudoku_subset.csv"

try:
    print("Leyendo las primeras 20 instancias de forma segura...")
    
    # Leemos forzando que las columnas sean interpretadas como texto puro (str)
    # nrows=20 asegura que no cargue los 650 MB en memoria
    df_chunk = pd.read_csv(ORIGINAL_DATASET, dtype=str, nrows=20)
    
    # Guardamos el archivo sin índices y sin alteraciones numéricas
    df_chunk.to_csv(SUBSET_DESTINO, index=False)
    
    print(f"¡Éxito! Se ha creado '{SUBSET_DESTINO}' con las 20 instancias intactas.")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{ORIGINAL_DATASET}' en esta carpeta.")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")