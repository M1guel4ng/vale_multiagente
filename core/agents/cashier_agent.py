class CashierAgent:
    def __init__(self, name: str):
        self.name = name

    def verify_purchase(self, products, voucher_amount: int, log_func=print):
        total = sum(p["price"] for p in products)
        log_func(f"\n[{self.name}] Verificando compra...")
        log_func(f"  Total productos = {total} Bs")
        log_func(f"  Vale = {voucher_amount} Bs")

        if total == voucher_amount:
            log_func(f"[{self.name}] ✅ Compra aceptada. Se usó el vale exactamente.")
            return True
        elif total < voucher_amount:
            log_func(f"[{self.name}] ⚠ Falta gastar {voucher_amount - total} Bs.")
            return False
        else:
            log_func(f"[{self.name}] ❌ Se excedió el monto del vale por {total - voucher_amount} Bs.")
            return False
