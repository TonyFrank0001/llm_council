
class CouncilOrchestrator:
    def __init__(self, models: List[ModelAdapter], max_rounds: int):
        self.models = models
        self.max_rounds = max_rounds

    def run_council(self, problem: str):
        for round in range(self.max_rounds):
            for model in self.models:
                response = model.generate_answer(problem)
                print(model.detail(), "->", response)
                print("-"*100)
        