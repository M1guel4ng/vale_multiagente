from core.city_map import CITY_NODES
from core.products_data import get_products_by_branch
from core.agents.taxi_agent import TaxiAgent
from core.agents.buyer_agent import BuyerAgent
from core.agents.cashier_agent import CashierAgent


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

    start = elegir_origen()

    taxi = TaxiAgent("AgenteTaxi")
    buyer = BuyerAgent("AgenteComprador")
    cashier = CashierAgent("AgenteCajero")

    print(f"\n[{taxi.name}] Calculando Hipermaxi más cercano desde {start}...")
    branch, route, cost = taxi.plan_to_nearest_hiper(start)

    if branch is None:
        print(f"[{taxi.name}] No se encontró ruta a ningún Hipermaxi. Terminando demo.")
        return

    print(f"[{taxi.name}] Hipermaxi más cercano: {branch}")
    print(f"[{taxi.name}] Ruta: {' -> '.join(route)} (costo aproximado: {cost:.2f})")

    productos_sucursal = get_products_by_branch(branch)
    print(f"\nProductos disponibles en {branch}:")
    for p in productos_sucursal:
        print(f"  - {p['name']} ({p['category']}) = {p['price']} Bs")

    print()
    voucher_amount = elegir_monto_vale()

    seleccion = buyer.plan_purchase(voucher_amount, productos_sucursal)

    if not seleccion:
        print("\nNo se pudo realizar una compra exacta con ese monto de vale.")
        return

    cashier.verify_purchase(seleccion, voucher_amount)

    print("\nFIN DE LA DEMO.\n")


if __name__ == "__main__":
    main()
