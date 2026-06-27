import customtkinter as ctk

"""
Este módulo define la clase ControlPanel, que representa la interfaz gráfica del panel de control del Sudoku.
Se encargará de manejar la selección de estrategias, la activación de heurísticas y la visualización de métricas de rendimiento.
Contendrá únicamente los botones, menús desplegables, checkboxes y etiquetas de métricas del panel derecho.

"""
class ControlPanel(ctk.CTkFrame):
    def __init__(self, master, app_context, **kwargs):
        super().__init__(master, **kwargs)
        self.app_context = app_context
        
        self.dibujar_componentes()

    def dibujar_componentes(self):
        # Título Sección Controles
        lbl_titulo = ctk.CTkLabel(self, text="Panel de Control", font=ctk.CTkFont(size=22, weight="bold"))
        lbl_titulo.pack(pady=(15, 20))

        # Selector de Instancia del Dataset (Sección 2.1 del informe)
        lbl_dataset = ctk.CTkLabel(self, text="Selecciona Instancia Dataset:", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_dataset.pack(pady=(10, 5), anchor="w", padx=25)

        # Creamos una lista de strings del "Sudoku 1" al "Sudoku 20"
        opciones_sudoku = [f"Sudoku {i+1}" for i in range(20)]
        self.dataset_menu = ctk.CTkOptionMenu(
            self,
            values=opciones_sudoku,
            command=self.app_context.cargar_sudoku_desde_dataset, # Función que crearemos en main.py
            width=200,
            fg_color="#2c3e50",
            button_color="#34495e"
        )
        self.dataset_menu.pack(pady=5)
        
        # Separador pequeño
        ctk.CTkLabel(self, text="⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯", text_color="#333333").pack(pady=5)

        # 1. Selector de Estrategia Principal
        lbl_algo = ctk.CTkLabel(self, text="Estrategia Algorítmica:", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_algo.pack(pady=(10, 5), anchor="w", padx=25)
        
        self.option_menu = ctk.CTkOptionMenu(
            self, 
            values=["Backtracking", "Fuerza Bruta"],
            command=self.controlar_checkbox_heuristica,
            width=200
        )
        self.option_menu.pack(pady=5)

        # 2. Checkbox para la Heurística Voraz (Avanzado)
        self.check_voraz = ctk.CTkCheckBox(
            self, 
            text="Optimizar con Heurística Voraz\n(Mínimos Candidatos / MRV)",
            font=ctk.CTkFont(size=12)
        )
        self.check_voraz.pack(pady=15, padx=25, anchor="w")

        # 3. Botón de Acción Principal
        self.btn_resolver = ctk.CTkButton(
            self, 
            text="Resolver Sudoku", 
            command=self.app_context.ejecutar_resolucion,  # Llama directo al orquestador en la app
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            fg_color="#1f6aa5",
            hover_color="#144870"
        )
        self.btn_resolver.pack(pady=10, padx=25, fill="x")

        # Separador Visual Simulado
        ctk.CTkLabel(self, text="⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯", text_color="gray").pack(pady=2)

        # 4. Panel de Métricas Experimentales
        lbl_metricas_tit = ctk.CTkLabel(self, text="Métricas de Rendimiento", font=ctk.CTkFont(size=16, weight="bold"))
        lbl_metricas_tit.pack(pady=(5, 10))

        # Guardamos las referencias en la app principal para que los algoritmos puedan actualizar sus textos
        self.app_context.lbl_tiempo = ctk.CTkLabel(self, text="Tiempo de ejecución: -- ms", font=ctk.CTkFont(size=13))
        self.app_context.lbl_tiempo.pack(pady=2, anchor="w", padx=30)

        self.app_context.lbl_nodos = ctk.CTkLabel(self, text="Nodos explorados: --", font=ctk.CTkFont(size=13))
        self.app_context.lbl_nodos.pack(pady=2, anchor="w", padx=30)

        self.app_context.lbl_retrocesos = ctk.CTkLabel(self, text="Cantidad de retrocesos: --", font=ctk.CTkFont(size=13))
        self.app_context.lbl_retrocesos.pack(pady=2, anchor="w", padx=30)

        self.app_context.lbl_valido = ctk.CTkLabel(self, text="Validación de solución: --", font=ctk.CTkFont(size=13))
        self.app_context.lbl_valido.pack(pady=(2, 15), anchor="w", padx=30)

    def controlar_checkbox_heuristica(self, estrategia_seleccionada):
        """Maneja la activación/desactivación del checkbox según la estrategia."""
        if estrategia_seleccionada == "Fuerza Bruta":
            self.check_voraz.deselect()
            self.check_voraz.configure(state="disabled")
        else:
            self.check_voraz.configure(state="normal")