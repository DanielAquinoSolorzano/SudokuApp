import customtkinter as ctk
import numpy as np
import time

# IMPORTACIÓN DE MÓDULOS MODULARES Y DESACOPLADOS
import core_algorithms as core
from sudoku_board import SudokuBoard
from control_panel import ControlPanel

import dataset_manager as db


# Configuración de estilo global
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

"""
Este módulo principal orquesta la aplicación de resolución de Sudokus.
Contiene la clase SudokuApp, que integra el tablero y el panel de control, y gestiona la interacción entre la interfaz gráfica y los algoritmos de resolución.
Se encarga de: 
1. Inicializar la ventana principal y sus componentes.
2. Leer los valores ingresados por el usuario en la interfaz.
3. Invocar los algoritmos de resolución según la estrategia seleccionada.
4. Actualizar la interfaz con los resultados y métricas de rendimiento.
"""

class SudokuApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuración de la Ventana Principal
        self.title("UPC - Resolución de Sudokus (Complejidad Algorítmica)")
        self.geometry("1050x650")
        self.resizable(False, False)

        # ---------------------------------------------------------
        # ESTADO INTERNO COMPARTIDO
        # ---------------------------------------------------------
        self.tablero_datos = np.zeros((9, 9), dtype=int)
        self.celdas_ui = {}
        
        # Referencias de salida para las métricas (Serán instanciadas por el ControlPanel)
        self.lbl_tiempo = None
        self.lbl_nodos = None
        self.lbl_retrocesos = None
        self.lbl_valido = None

        self.crear_interfaz()

        # AL INICIAR: Cargamos automáticamente el primer Sudoku del dataset
        self.cargar_sudoku_desde_dataset("Sudoku 1")

    def crear_interfaz(self):
        # Configurar rejilla principal de la ventana
        self.grid_columnconfigure(0, weight=2)  # Espacio del Tablero
        self.grid_columnconfigure(1, weight=1)  # Espacio del Panel
        self.grid_rowconfigure(0, weight=1)

        # 1. Instanciar el Componente del Tablero (Izquierdo)
        self.board_ui = SudokuBoard(self, app_context=self, corner_radius=10)
        self.board_ui.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # 2. Instanciar el Componente del Panel de Control (Derecho)
        self.panel_ui = ControlPanel(self, app_context=self, corner_radius=10)
        self.panel_ui.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

    def leer_tablero_interfaz(self):
        """Extrae los valores numéricos ingresados en las celdas de la UI."""
        for fila in range(9):
            for col in range(9):
                valor_texto = self.celdas_ui[(fila, col)].get().strip()
                if valor_texto.isdigit() and 1 <= int(valor_texto) <= 9:
                    self.tablero_datos[fila, col] = int(valor_texto)
                else:
                    self.tablero_datos[fila, col] = 0

    def actualizar_tablero_interfaz(self):
        """Refleja los valores de la matriz de datos directo a la pantalla."""
        for fila in range(9):
            for col in range(9):
                valor = self.tablero_datos[fila, col]
                self.celdas_ui[(fila, col)].delete(0, ctk.END)
                if valor != 0:
                    self.celdas_ui[(fila, col)].insert(0, str(valor))

    def cargar_sudoku_desde_dataset(self, texto_seleccionado):
        """
        Gatillo del OptionMenu. Extrae el índice numérico seleccionado,
        invoca al dataset_manager y actualiza la matriz en pantalla.
        """
        # Extraer el número del string "Sudoku X" -> índice base 0
        indice = int(texto_seleccionado.split(" ")[1]) - 1
        
        # Llamamos al módulo desacoplado
        tablero_cargado = db.obtener_tablero_instancia(indice)
        
        if tablero_cargado is not None:
            self.tablero_datos = tablero_cargado.copy()
            self.actualizar_tablero_interfaz()
            # Limpiar las etiquetas de rendimiento del juego anterior
            self.lbl_tiempo.configure(text="Tiempo de ejecución: -- ms")
            self.lbl_nodos.configure(text="Nodos explorados: --")
            self.lbl_retrocesos.configure(text="Cantidad de retrocesos: --")
            self.lbl_valido.configure(text="Validación de solución: --", text_color="gray")
        else:
            print("Error: No se pudo cargar la instancia. Verifica el archivo csv.")
    
    def ejecutar_resolucion(self):
        """Orquesta la lectura, invocación de algoritmos y despliegue de métricas."""
        self.leer_tablero_interfaz()
        
        # Recuperamos las opciones directamente desde el componente del panel
        estrategia = self.panel_ui.option_menu.get()
        usar_heuristica = self.panel_ui.check_voraz.get() == 1
        
        # Reset de métricas experimentales
        self.nodos_explorados = 0
        self.retrocesos = 0
        
        tiempo_inicio = time.perf_counter()
        
        exito = False
        if estrategia == "Backtracking":
            if usar_heuristica:
                print("Iniciando: Backtracking con Heurística Voraz...")
                exito = core.algoritmo_backtracking_voraz(self)
            else:
                print("Iniciando: Backtracking convencional...")
                exito = core.algoritmo_backtracking_estandar(self)
        elif estrategia == "Fuerza Bruta":
            print("Iniciando: Fuerza Bruta...")
            exito = core.algoritmo_fuerza_bruta(self)

        tiempo_total_ms = (time.perf_counter() - tiempo_inicio) * 1000

        self.actualizar_tablero_interfaz()

        # Renderizar los resultados empíricos directamente en las etiquetas compartidas
        self.lbl_tiempo.configure(text=f"Tiempo de ejecución: {tiempo_total_ms:.2f} ms")
        self.lbl_nodos.configure(text=f"Nodos explorados: {self.nodos_explorados}")
        self.lbl_retrocesos.configure(text=f"Cantidad de retrocesos: {self.retrocesos}")
        
        if exito:
            self.lbl_valido.configure(text="Validación de solución: ÉXITO ✔", text_color="green")
        else:
            self.lbl_valido.configure(text="Validación de solución: SIN SOLUCIÓN ✘", text_color="red")

if __name__ == "__main__":
    app = SudokuApp()
    app.mainloop()