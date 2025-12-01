from ..search_taxi import a_star_route, plan_to_nearest_hiper


class TaxiAgent:
    def __init__(self, name: str):
        self.name = name

    def plan_route(self, start: str, goal: str):
        return a_star_route(start, goal)

    def plan_to_nearest_hiper(self, start: str):
        return plan_to_nearest_hiper(start)
