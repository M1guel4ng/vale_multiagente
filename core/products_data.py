# Lista demo de productos por sucursal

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
