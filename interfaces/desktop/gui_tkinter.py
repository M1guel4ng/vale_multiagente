import tkinter as tk
from tkinter import ttk, messagebox

from core.city_map import CITY_NODES, CITY_GRAPH
from core.products_data import get_products_by_branch
from core.agents.taxi_agent import TaxiAgent
from core.agents.buyer_agent import BuyerAgent
from core.agents.cashier_agent import CashierAgent


class ValeNavidenoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Vale Navideño - Demo Multiagente")
        self.geometry("1000x650")

        self.taxi = TaxiAgent("AgenteTaxi")
        self.buyer = BuyerAgent("AgenteComprador")
        self.cashier = CashierAgent("AgenteCajero")

        # Guardaremos posiciones de nodos dibujados en el canvas
        self.node_screen_pos = {}

        self._build_widgets()
        self._draw_city_graph()  # dibujar grafo inicial

    # ==========================
    # Construcción de la UI
    # ==========================

    def _build_widgets(self):
        # Layout principal: arriba controles, abajo dividido en 2 columnas (canvas + derecha)
        top_frame = tk.Frame(self)
        top_frame.pack(fill="x", padx=10, pady=8)

        # Origen
        tk.Label(top_frame, text="Origen:").grid(row=0, column=0, sticky="w")
        self.origin_var = tk.StringVar()
        origins = list(CITY_NODES.keys())
        self.origin_combo = ttk.Combobox(
            top_frame,
            textvariable=self.origin_var,
            values=origins,
            state="readonly",
            width=20,
        )
        self.origin_combo.grid(row=0, column=1, padx=5)
        self.origin_combo.current(0)

        # Monto del vale
        tk.Label(top_frame, text="Monto del vale (Bs):").grid(
            row=0, column=2, sticky="w", padx=(20, 0)
        )
        self.voucher_var = tk.StringVar(value="50")
        self.voucher_entry = tk.Entry(top_frame, textvariable=self.voucher_var, width=10)
        self.voucher_entry.grid(row=0, column=3, padx=5)

        # Botón ejecutar
        self.run_button = tk.Button(top_frame, text="Simular", command=self.run_simulation)
        self.run_button.grid(row=0, column=4, padx=10)

        # Frame inferior: izquierda canvas, derecha productos + logs
        bottom_frame = tk.Frame(self)
        bottom_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # --- Canvas para grafo de ciudad ---
        canvas_frame = tk.LabelFrame(bottom_frame, text="Mapa de la ciudad (Grafo del Taxi)")
        canvas_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        self.canvas = tk.Canvas(canvas_frame, bg="white")
        self.canvas.pack(fill="both", expand=True, padx=5, pady=5)

        # --- Derecha: productos + logs ---
        right_frame = tk.Frame(bottom_frame)
        right_frame.pack(side="right", fill="both", expand=True)

        # Tabla de productos
        products_frame = tk.LabelFrame(right_frame, text="Productos en Hipermaxi seleccionado")
        products_frame.pack(fill="both", expand=False, padx=5, pady=(0, 5))

        self.products_tree = ttk.Treeview(
            products_frame,
            columns=("name", "category", "price"),
            show="headings",
            height=8,
        )
        self.products_tree.heading("name", text="Producto")
        self.products_tree.heading("category", text="Categoría")
        self.products_tree.heading("price", text="Precio (Bs)")
        self.products_tree.column("name", width=180)
        self.products_tree.column("category", width=100)
        self.products_tree.column("price", width=80, anchor="e")
        self.products_tree.pack(side="left", fill="both", expand=True)

        scroll_prod = tk.Scrollbar(products_frame, command=self.products_tree.yview)
        self.products_tree.configure(yscrollcommand=scroll_prod.set)
        scroll_prod.pack(side="right", fill="y")

        # Área de logs
        log_frame = tk.LabelFrame(right_frame, text="Simulación de agentes (Taxi, Comprador, Cajero)")
        log_frame.pack(fill="both", expand=True, padx=5, pady=(5, 0))

        self.log_text = tk.Text(log_frame, wrap="word")
        self.log_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        scroll_log = tk.Scrollbar(log_frame, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scroll_log.set)
        scroll_log.pack(side="right", fill="y")

    # ==========================
    # Utilidades de LOG
    # ==========================

    def log(self, msg: str):
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)

    def clear_log(self):
        self.log_text.delete("1.0", tk.END)

    # ==========================
    # Dibujo del grafo de ciudad
    # ==========================

    def _draw_city_graph(self, route=None):
        """
        Dibuja el grafo de la ciudad.
        Si route no es None, resalta la ruta del taxi.
        """
        self.canvas.delete("all")
        self.node_screen_pos.clear()

        # Determinar rangos de coordenadas del modelo
        xs = [coord[0] for coord in CITY_NODES.values()]
        ys = [coord[1] for coord in CITY_NODES.values()]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        padding = 40
        width = self.canvas.winfo_width() or 400
        height = self.canvas.winfo_height() or 300

        # Evitar división entre cero
        span_x = max(max_x - min_x, 1)
        span_y = max(max_y - min_y, 1)

        def model_to_screen(mx, my):
            # Escalar a [padding, width-padding] y [padding, height-padding]
            sx = padding + (mx - min_x) / span_x * (width - 2 * padding)
            sy = padding + (my - min_y) / span_y * (height - 2 * padding)
            # Invertir eje Y para que "arriba" sea menor valor
            sy = height - sy
            return sx, sy

        # Precalcular posiciones de nodos
        for name, (mx, my) in CITY_NODES.items():
            sx, sy = model_to_screen(mx, my)
            self.node_screen_pos[name] = (sx, sy)

        # Dibujar aristas
        for node, neighbors in CITY_GRAPH.items():
            x1, y1 = self.node_screen_pos[node]
            for neighbor, _cost in neighbors:
                x2, y2 = self.node_screen_pos[neighbor]
                # Dibujamos línea base gris
                self.canvas.create_line(x1, y1, x2, y2, fill="#cccccc")

        # Si tenemos ruta, resaltamos sus aristas
        if route and len(route) > 1:
            for i in range(len(route) - 1):
                n1 = route[i]
                n2 = route[i + 1]
                x1, y1 = self.node_screen_pos[n1]
                x2, y2 = self.node_screen_pos[n2]
                self.canvas.create_line(x1, y1, x2, y2, width=3, fill="blue")

        # Dibujar nodos
        r = 10
        for name, (sx, sy) in self.node_screen_pos.items():
            # ¿Es Hipermaxi?
            if name.startswith("Hipermaxi"):
                fill = "orange"
            else:
                fill = "white"

            # Si está en la ruta, resaltarlo
            outline = "black"
            if route and name in route:
                outline = "blue"
                fill = "#aaddff"

            self.canvas.create_oval(sx - r, sy - r, sx + r, sy + r, fill=fill, outline=outline, width=2)
            self.canvas.create_text(sx, sy - 15, text=name, font=("Arial", 8), anchor="s")

    # ==========================
    # Lógica principal de simulación
    # ==========================

    def run_simulation(self):
        self.clear_log()
        self.products_tree.delete(*self.products_tree.get_children())

        origin = self.origin_var.get()
        try:
            voucher_amount = int(self.voucher_var.get())
            if voucher_amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Monto del vale inválido. Ingresa un entero positivo.")
            return

        self.log("=====================================")
        self.log("   DEMO MULTIAGENTE - VALE NAVIDEÑO  ")
        self.log("=====================================\n")

        # 1. Taxi → Hipermaxi más cercano
        self.log(f"[{self.taxi.name}] Calculando Hipermaxi más cercano desde {origin}...")
        branch, route, cost = self.taxi.plan_to_nearest_hiper(origin)

        if branch is None:
            self.log(f"[{self.taxi.name}] No se encontró ruta a ningún Hipermaxi.")
            self._draw_city_graph()
            return

        self.log(f"[{self.taxi.name}] Hipermaxi más cercano: {branch}")
        self.log(f"[{self.taxi.name}] Ruta: {' -> '.join(route)} (costo aprox: {cost:.2f})")

        # Redibujar grafo resaltando la ruta
        self._draw_city_graph(route=route)

        # 2. Mostrar productos de esa sucursal en la tabla
        productos_sucursal = get_products_by_branch(branch)
        self.log(f"\nProductos disponibles en {branch}:")
        for p in productos_sucursal:
            self.log(f"  - {p['name']} ({p['category']}) = {p['price']} Bs")
            self.products_tree.insert(
                "",
                tk.END,
                values=(p["name"], p["category"], f"{p['price']}"),
            )

        # 3. Agente comprador → planifica compra
        seleccion = self.buyer.plan_purchase(voucher_amount, productos_sucursal, log_func=self.log)

        if not seleccion:
            self.log("\nNo se pudo realizar una compra exacta con ese monto de vale.")
            return

        # 4. Agente cajero → verifica
        self.cashier.verify_purchase(seleccion, voucher_amount, log_func=self.log)

        self.log("\nFIN DE LA DEMO.\n")


if __name__ == "__main__":
    app = ValeNavidenoApp()
    app.mainloop()
