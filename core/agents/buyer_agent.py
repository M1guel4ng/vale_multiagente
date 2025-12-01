from ..search_vale import a_star_select_products


class BuyerAgent:
    def __init__(self, name: str):
        self.name = name

    def plan_purchase(self, voucher_amount: int, products, log_func=print):
        log_func(f"\n[{self.name}] Buscando combinación para vale de {voucher_amount} Bs...")
        solution = a_star_select_products(products, voucher_amount)
        if not solution:
            log_func(f"[{self.name}] No se encontró combinación exacta.")
            return None

        total = sum(p["price"] for p in solution)
        log_func(f"[{self.name}] Combinación encontrada (total = {total} Bs):")
        for p in solution:
            log_func(f"  - {p['name']} ({p['category']}) = {p['price']} Bs")
        return solution
