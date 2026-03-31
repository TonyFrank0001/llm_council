from models.base import ModelAdapter
from openai import OpenAI

class OpenAIAdapter(ModelAdapter):
    def __init__(self, model_id: str, api_key: str):
        self.model_id = model_id
        self.client = self.get_client(api_key)

    def get_client(self, api_key: str):
        '''
        This function returns a client object for the OpenAI API after authenticating with the API key.
        '''
        return OpenAI(api_key = api_key)
    
    def generate_answer(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model_id,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content