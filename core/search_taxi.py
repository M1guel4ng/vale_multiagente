import heapq
import math
from .city_map import CITY_GRAPH, CITY_NODES, HIPER_BRANCHES, euclidean_distance


def a_star_route(start: str, goal: str):
    """
    A* sobre el grafo de la ciudad.
    Estado: nodo actual.
    """
    if start not in CITY_GRAPH or goal not in CITY_GRAPH:
        return None, math.inf

    open_set = []
    g_start = 0.0
    h_start = euclidean_distance(start, goal)
    f_start = g_start + h_start
    heapq.heappush(open_set, (f_start, g_start, start, [start]))

    best_g = {start: g_start}

    while open_set:
        f, g, current, path = heapq.heappop(open_set)

        if current == goal:
            return path, g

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


def plan_to_nearest_hiper(start: str):
    """
    Calcula el Hipermaxi más cercano desde 'start'.
    Devuelve (nombre_sucursal, ruta, costo).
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
