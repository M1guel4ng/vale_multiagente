import heapq
import math


def heuristic_vale(remaining: int, max_price: int) -> float:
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
      i = índice del producto
      remaining = monto que falta gastar

    Acciones:
      - SALTAR(i)  -> (i+1, remaining)
      - TOMAR(i)   -> (i+1, remaining - price_i) si price_i <= remaining
    Meta:
      remaining == 0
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

        if remaining == 0:
            return reconstruct_selection(products, decisions)

        if i >= n:
            continue

        if g > best_g.get((i, remaining), math.inf):
            continue

        # SALTAR(i)
        next_state_skip = (i + 1, remaining)
        g_skip = g + 1
        if g_skip < best_g.get(next_state_skip, math.inf):
            best_g[next_state_skip] = g_skip
            h_skip = heuristic_vale(remaining, max_price)
            f_skip = g_skip + h_skip
            heapq.heappush(open_set, (f_skip, g_skip, next_state_skip, decisions + [False]))

        # TOMAR(i)
        price_i = products[i]["price"]
        if price_i <= remaining:
            next_state_take = (i + 1, remaining - price_i)
            g_take = g + 1
            if g_take < best_g.get(next_state_take, math.inf):
                best_g[next_state_take] = g_take
                h_take = heuristic_vale(remaining - price_i, max_price)
                f_take = g_take + h_take
                heapq.heappush(open_set, (f_take, g_take, next_state_take, decisions + [True]))

    return None
