import customtkinter as ctk
import numpy as np

class SudokuBoard(ctk.CTkFrame):
    def __init__(self, master, app_context, **kwargs):
        super().__init__(master, **kwargs)
        self.app_context = app_context
        
        # Registrar la función de validación en el sistema de Tkinter
        self.vcmd = (self.register(self.validar_entrada), '%P')
        
        # Configurar la rejilla interna del tablero
        for i in range(9):
            self.grid_rowconfigure(i, weight=1)
            self.grid_columnconfigure(i, weight=1)
            
        self.dibujar_tablero()

    def validar_entrada(self, texto_futuro):
        """
        Filtra en tiempo real lo que el usuario intenta escribir.
        %P devuelve cómo quedaría el texto de la celda si se acepta el cambio.
        """
        # Permitir que la celda se quede vacía (borrar el número)
        if texto_futuro == "":
            return True
            
        # Validar que sea un único carácter y que esté estrictamente entre '1' y '9'
        if len(texto_futuro) == 1 and texto_futuro.isdigit() and texto_futuro != '0':
            return True
            
        # Si no cumple, rechaza la pulsación del teclado (no escribe nada)
        return False

    def dibujar_tablero(self):
        """Construye visualmente la rejilla aplicando colores alternados por subcuadrantes."""
        for fila in range(9):
            for col in range(9):
                bloque_fila = fila // 3
                bloque_col = col // 3
                
                if (bloque_fila + bloque_col) % 2 == 0:
                    color_fondo = "#2d2d2d"
                    color_borde = "#3d3d3d"
                else:
                    color_fondo = "#1e1e1e"
                    color_borde = "#2a2a2a"

                celda = ctk.CTkEntry(
                    self, 
                    width=45, 
                    height=45, 
                    justify="center", 
                    font=ctk.CTkFont(size=18, weight="bold"),
                    fg_color=color_fondo,
                    border_color=color_borde,
                    corner_radius=4,
                    # ENLACE DE LA VALIDACIÓN ACTIVA:
                    validate="key",
                    validatecommand=self.vcmd
                )
                celda.grid(row=fila, column=col, padx=2, pady=2, sticky="nsew")
                
                # Guardamos las referencias en el diccionario compartido en la app principal
                self.app_context.celdas_ui[(fila, col)] = celda