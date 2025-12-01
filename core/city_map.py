import math

# Nodos simplificados de Cochabamba + sucursales Hipermaxi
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
    (x1, y1) = CITY_NODES[a]
    (x2, y2) = CITY_NODES[b]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
