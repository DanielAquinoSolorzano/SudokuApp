import pandas as pd
import numpy as np
import os

# Nombre del archivo filtrado que usará la aplicación
CSV_FILE = "sudoku_subset.csv"


def obtener_tablero_instancia(indice):
    """
    Lee el archivo CSV local y extrae la instancia seleccionada (0 a 19).
    Transforma la cadena de 81 caracteres en una matriz numérica 9x9 de NumPy.
    """
    if not os.path.exists(CSV_FILE):
        return None
        
    try:
        # Cargar el archivo asegurando que lea las cadenas de texto sin perder ceros iniciales
        df = pd.read_csv(CSV_FILE, dtype=str)
        
        if indice < 0 or indice >= len(df):
            return None
            
        # Extraer la cadena de la columna 'puzzle'
        cadena_puzzle = df.iloc[indice]['puzzle']
        
        # Convertir la cadena de 81 caracteres en una matriz de 9x9
        tablero = np.array([int(caracter) for caracter in cadena_puzzle]).reshape(9, 9)
        return tablero
        
    except Exception as e:
        print(f"Error al leer el dataset: {e}")
        return None