from models.base import ModelAdapter
from google import genai


class GoogleModelAdapter(ModelAdapter):
    def __init__(self, model_id: str, api_key: str):
        self.model_id = model_id
        self.client = self.get_client(api_key)

    def get_client(self, api_key: str):
        '''
        This function returns a client object for the Google API after authenticating with the API key.
        Args:
            api_key: The API key for the Google API.
        Returns:
            A client object for the Google API.
        '''
        return genai.Client(api_key = api_key)
    
    def detail(self) -> str:
        return f"{self.model_id}"

    def generate_answer(self, prompt: str) -> str:
        return self.client.models.generate_content(model=self.model_id, contents=prompt).text
