import math
import heapq

# ==========================
# 1. DATOS DEL MAPA (TAXI)
# ==========================

# Coordenadas (x, y) simplificadas de algunos puntos de Cochabamba + Hipermaxi
CITY_NODES = {
    "Plaza_Colon": (0, 0),
    "Sarco": (1, 0),
    "Recolleta": (2, 0),
    "Hipermaxi_Centro": (3, 0),
    "Queru_Queru": (0, 1),
    "Hipermaxi_Norte": (1, 2),
    "Hipermaxi_Sur": (0, -2),
    "Av_America": (2, 1),
}

# Grafo con conexiones entre nodos (vecino, costo aproximado)
CITY_GRAPH = {
    "Plaza_Colon": [("Sarco", 1), ("Queru_Queru", 1.5)],
    "Sarco": [("Plaza_Colon", 1), ("Recolleta", 1), ("Av_America", 1.2)],
    "Recolleta": [("Sarco", 1), ("Hipermaxi_Centro", 1)],
    "Hipermaxi_Centro": [("Recolleta", 1)],
    "Queru_Queru": [("Plaza_Colon", 1.5), ("Hipermaxi_Sur", 2.5)],
    "Hipermaxi_Sur": [("Queru_Queru", 2.5)],
    "Av_America": [("Sarco", 1.2), ("Hipermaxi_Norte", 1.5)],
    "Hipermaxi_Norte": [("Av_America", 1.5)],
}

HIPER_BRANCHES = ["Hipermaxi_Centro", "Hipermaxi_Norte", "Hipermaxi_Sur"]


def euclidean_distance(a: str, b: str) -> float:
    """Distancia euclidiana entre dos nodos del mapa."""
    (x1, y1) = CITY_NODES[a]
    (x2, y2) = CITY_NODES[b]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def a_star_route(start: str, goal: str):
    """
    A* sobre el grafo de la ciudad.
    Estado STRIPS implícito: En(Taxi, lugarActual)
    Acción: MOVER(lugarActual, vecino)
    """

    if start not in CITY_GRAPH or goal not in CITY_GRAPH:
        return None, math.inf

    # Cola de prioridad: (f, g, nodo_actual, ruta)
    open_set = []
    g_start = 0.0
    h_start = euclidean_distance(start, goal)
    f_start = g_start + h_start
    heapq.heappush(open_set, (f_start, g_start, start, [start]))

    best_g = {start: g_start}

    while open_set:
        f, g, current, path = heapq.heappop(open_set)

        if current == goal:
            return path, g  # ruta y costo acumulado

        if g > best_g.get(current, float("inf")):
            continue

        for neighbor, cost in CITY_GRAPH[current]:
            tentative_g = g + cost
            if tentative_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = tentative_g
                h = euclidean_distance(neighbor, goal)
                f_new = tentative_g + h
                heapq.heappush(open_set, (f_new, tentative_g, neighbor, path + [neighbor]))

    return None, math.inf


class TaxiAgent:
    def __init__(self, name: str):
        self.name = name

    def plan_route(self, start: str, goal: str):
        route, cost = a_star_route(start, goal)
        return route, cost

    def plan_to_nearest_hiper(self, start: str):
        """
        Calcula a qué Hipermaxi se llega con menor costo desde 'start'.
        Devuelve (nombre_sucursal, ruta, costo) o (None, None, inf) si no hay ruta.
        """
        best_branch = None
        best_route = None
        best_cost = math.inf

        for branch in HIPER_BRANCHES:
            route, cost = a_star_route(start, branch)
            if route is not None and cost < best_cost:
                best_branch = branch
                best_route = route
                best_cost = cost

        return best_branch, best_route, best_cost


# ==========================
# 2. DATOS DE PRODUCTOS
# ==========================

PRODUCTS = [
    # --- Hipermaxi Centro ---
    {"id": 1, "name": "Coca Cola 2L", "price": 15, "category": "Bebidas", "branch": "Hipermaxi_Centro"},
    {"id": 2, "name": "Jugo Del Valle 1L", "price": 12, "category": "Bebidas", "branch": "Hipermaxi_Centro"},
    {"id": 3, "name": "Agua Cielo 2L", "price": 8, "category": "Bebidas", "branch": "Hipermaxi_Centro"},

    {"id": 10, "name": "Papas fritas 90g", "price": 7, "category": "Snacks", "branch": "Hipermaxi_Centro"},
    {"id": 11, "name": "Maní salado 200g", "price": 10, "category": "Snacks", "branch": "Hipermaxi_Centro"},
    {"id": 12, "name": "Chocolate en barra", "price": 9, "category": "Snacks", "branch": "Hipermaxi_Centro"},

    {"id": 20, "name": "Panetón 1kg", "price": 30, "category": "Panadería", "branch": "Hipermaxi_Centro"},
    {"id": 21, "name": "Pan molido 500g", "price": 6, "category": "Panadería", "branch": "Hipermaxi_Centro"},
    {"id": 22, "name": "Marraqueta x4", "price": 5, "category": "Panadería", "branch": "Hipermaxi_Centro"},

    # --- Hipermaxi Norte ---
    {"id": 30, "name": "Leche entera 1L", "price": 9, "category": "Lácteos", "branch": "Hipermaxi_Norte"},
    {"id": 31, "name": "Yogurt bebible 1L", "price": 11, "category": "Lácteos", "branch": "Hipermaxi_Norte"},
    {"id": 32, "name": "Queso mozzarella 250g", "price": 18, "category": "Lácteos", "branch": "Hipermaxi_Norte"},

    {"id": 40, "name": "Shampoo 400ml", "price": 20, "category": "Cuidado personal", "branch": "Hipermaxi_Norte"},
    {"id": 41, "name": "Jabón de tocador", "price": 5, "category": "Cuidado personal", "branch": "Hipermaxi_Norte"},

    # --- Hipermaxi Sur ---
    {"id": 50, "name": "Detergente 1kg", "price": 22, "category": "Cuidados del Hogar", "branch": "Hipermaxi_Sur"},
    {"id": 51, "name": "Lavavajilla 750ml", "price": 14, "category": "Cuidados del Hogar", "branch": "Hipermaxi_Sur"},
    {"id": 52, "name": "Suavizante 1L", "price": 16, "category": "Cuidados del Hogar", "branch": "Hipermaxi_Sur"},

    {"id": 60, "name": "Comida perro 1kg", "price": 25, "category": "Mascotas", "branch": "Hipermaxi_Sur"},
    {"id": 61, "name": "Comida gato 1kg", "price": 23, "category": "Mascotas", "branch": "Hipermaxi_Sur"},
]


def get_products_by_branch(branch: str):
    return [p for p in PRODUCTS if p["branch"] == branch]


# ======================================
# 3. BÚSQUEDA A* PARA EL VALE (COMPRADOR)
# ======================================

def heuristic_vale(remaining: int, max_price: int) -> float:
    """
    Heurística: mínimo número de productos necesarios
    asumiendo que siempre usamos el producto más caro.
    """
    if remaining <= 0:
        return 0.0
    return remaining / max_price


def reconstruct_selection(products, decisions):
    chosen = []
    for take, p in zip(decisions, products):
        if take:
            chosen.append(p)
    return chosen


def a_star_select_products(products, voucher_amount: int):
    """
    Estado = (i, remaining)
      i = índice del producto que estoy considerando
      remaining = monto que falta gastar

    Acciones:
      - SALTAR(i)  -> (i+1, remaining)
      - TOMAR(i)   -> (i+1, remaining - price_i)   si price_i <= remaining

    Meta:
      remaining == 0  (se gastó el vale exactamente)
    """

    n = len(products)
    if n == 0:
        return None

    max_price = max(p["price"] for p in products) if products else 1

    start_state = (0, voucher_amount)
    g_start = 0
    h_start = heuristic_vale(voucher_amount, max_price)
    f_start = g_start + h_start

    open_set = []
    heapq.heappush(open_set, (f_start, g_start, start_state, []))

    best_g = {start_state: g_start}

    while open_set:
        f, g, (i, remaining), decisions = heapq.heappop(open_set)

        # Meta
        if remaining == 0:
            return reconstruct_selection(products, decisions)

        # No hay más productos y todavía falta
        if i >= n:
            continue

        if g > best_g.get((i, remaining), float("inf")):
            continue

        # ACCIÓN 1: SALTAR PRODUCTO i
        next_state_skip = (i + 1, remaining)
        g_skip = g + 1
        if g_skip < best_g.get(next_state_skip, float("inf")):
            best_g[next_state_skip] = g_skip
            h_skip = heuristic_vale(remaining, max_price)
            f_skip = g_skip + h_skip
            heapq.heappush(open_set, (f_skip, g_skip, next_state_skip, decisions + [False]))

        # ACCIÓN 2: TOMAR PRODUCTO i (si no excede)
        price_i = products[i]["price"]
        if price_i <= remaining:
            next_state_take = (i + 1, remaining - price_i)
            g_take = g + 1
            if g_take < best_g.get(next_state_take, float("inf")):
                best_g[next_state_take] = g_take
                h_take = heuristic_vale(remaining - price_i, max_price)
                f_take = g_take + h_take
                heapq.heappush(open_set, (f_take, g_take, next_state_take, decisions + [True]))

    # No se encontró combinación exacta
    return None


class BuyerAgent:
    def __init__(self, name: str):
        self.name = name

    def plan_purchase(self, voucher_amount: int, products):
        print(f"\n[{self.name}] Buscando combinación para vale de {voucher_amount} Bs...")
        solution = a_star_select_products(products, voucher_amount)
        if not solution:
            print(f"[{self.name}] No se encontró combinación exacta.")
            return None

        total = sum(p["price"] for p in solution)
        print(f"[{self.name}] Combinación encontrada (total = {total} Bs):")
        for p in solution:
            print(f"  - {p['name']} ({p['category']}) = {p['price']} Bs")
        return solution


# ==========================
# 4. AGENTE CAJERO
# ==========================

class CashierAgent:
    def __init__(self, name: str):
        self.name = name

    def verify_purchase(self, products, voucher_amount: int):
        total = sum(p["price"] for p in products)
        print(f"\n[{self.name}] Verificando compra...")
        print(f"  Total productos = {total} Bs")
        print(f"  Vale = {voucher_amount} Bs")

        if total == voucher_amount:
            print(f"[{self.name}] ✅ Compra aceptada. Se usó el vale exactamente.")
            return True
        elif total < voucher_amount:
            print(f"[{self.name}] ⚠ Falta gastar {voucher_amount - total} Bs.")
            return False
        else:
            print(f"[{self.name}] ❌ Se excedió el monto del vale por {total - voucher_amount} Bs.")
            return False


# ==========================
# 5. DEMO EN CONSOLA
# ==========================

def elegir_origen():
    print("Puntos de partida disponibles:")
    nodes = list(CITY_NODES.keys())
    for idx, name in enumerate(nodes, start=1):
        print(f"  {idx}. {name}")
    while True:
        try:
            op = int(input("Elige el número de tu punto de partida: "))
            if 1 <= op <= len(nodes):
                return nodes[op - 1]
        except ValueError:
            pass
        print("Opción inválida, intenta de nuevo.")


def elegir_monto_vale():
    while True:
        try:
            monto = int(input("Ingresa el monto del vale (entero, ej. 50): "))
            if monto > 0:
                return monto
        except ValueError:
            pass
        print("Monto inválido, intenta de nuevo.")


def main():
    print("=====================================")
    print("   DEMO MULTIAGENTE - VALE NAVIDEÑO  ")
    print("=====================================\n")

    # 1. Elegir origen
    start = elegir_origen()

    # 2. Crear agentes
    taxi = TaxiAgent("AgenteTaxi")
    buyer = BuyerAgent("AgenteComprador")
    cashier = CashierAgent("AgenteCajero")

    # 3. Taxi → buscar Hipermaxi más cercano
    print(f"\n[{taxi.name}] Calculando Hipermaxi más cercano desde {start}...")
    branch, route, cost = taxi.plan_to_nearest_hiper(start)

    if branch is None:
        print(f"[{taxi.name}] No se encontró ruta a ningún Hipermaxi. Terminando demo.")
        return

    print(f"[{taxi.name}] Hipermaxi más cercano: {branch}")
    print(f"[{taxi.name}] Ruta: {' -> '.join(route)} (costo aproximado: {cost:.2f})")

    # 4. Mostrar productos de esa sucursal
    productos_sucursal = get_products_by_branch(branch)
    print(f"\nProductos disponibles en {branch}:")
    for p in productos_sucursal:
        print(f"  - {p['name']} ({p['category']}) = {p['price']} Bs")

    # 5. Pedir monto del vale
    print()
    voucher_amount = elegir_monto_vale()

    # 6. Comprador → planificar compra
    seleccion = buyer.plan_purchase(voucher_amount, productos_sucursal)

    if not seleccion:
        print("\nNo se pudo realizar una compra exacta con ese monto de vale.")
        return

    # 7. Cajero → verificar compra
    cashier.verify_purchase(seleccion, voucher_amount)

    print("\nFIN DE LA DEMO.\n")


if __name__ == "__main__":
    main()
