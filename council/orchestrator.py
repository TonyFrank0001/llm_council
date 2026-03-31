
class CouncilOrchestrator:
    def __init__(self, models: List[ModelAdapter], max_rounds: int):
        self.models = models
        self.max_rounds = max_rounds

    def _create_initial_prompt(self, problem):
        return f"you are in a counsil of AI solving / Answring this : {problem} answer in 20 words"        

    def _create_discussion_prompt(self, problem, history, round, model_detail):
        formatted_history = []
        for entry in history[round]:
            if entry['model'] == model_detail:
                continue
            formatted_history.append(
                f"Model: {entry['model']}:\n{entry['response']}"
            )
        
        history_text = "\n\n".join(formatted_history)
        
        # Create discussion prompt
        prompt = f"""
                These are the points other models respond with:
                {history_text}

                Review the responses from other models. Do you agree or disagree? 
                Provide your updated answer and reasoning. If you agree with a previous 
                response, state which one and why. If you disagree, explain your position.
                Be concise but thorough. answer in 20 words"""
        
        return prompt


    def run_council(self, problem: str):
        for model in self.models:
            response = model.send_message(problem)
            return response

    def discuss(self, problem: str):

        discussion_history = {}

        for round_num in range(self.max_rounds):
            round_history = []

            for model in self.models:
                model_response = {}
                if round_num == 0:
                    prompt = self._create_initial_prompt(problem)
                else:
                    prompt = self._create_discussion_prompt(problem, discussion_history, round_num-1, model.detail()) #we need to build query based on the previous round

                try:
                    print("--"*10)
                    print(f"prompt for {model.detail()} : ", prompt)
                    print("--"*10)

                    response = model.send_message(prompt)

                    print(model.detail()," : ",response)
                    model_response["model"] = model.detail()
                    model_response["response"] = response
                    round_history.append(model_response)
                except Exception as e:
                    print(f"Error getting response from the model {model.detail()} in round {str(round_num)}: {str(e)}")
                    
            
            discussion_history[round_num] = round_history
            
                     

                    



