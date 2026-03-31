from models.base import ModelAdapter
from google import genai


class GoogleModelAdapter(ModelAdapter):
    def __init__(self, model_id: str, api_key: str):
        self.model_id = model_id
        self.client = self.get_client(api_key)
        self.chat = self.open_chat()

    def get_client(self, api_key: str):
        '''
        This function returns a client object for the Google API after authenticating with the API key.
        Args:
            api_key: The API key for the Google API.
        Returns:
            A client object for the Google API.
        '''
        return genai.Client(api_key = api_key)

    def open_chat(self) -> str:
        '''
        This function opens a chat session with the Google API.
        Returns:
            A chat object for the Google API.
        '''
        return self.client.chats.create(model=self.model_id)

    
    def detail(self) -> str:
        return f"{self.model_id}"

    def generate_answer(self, prompt: str) -> str:
        return self.client.models.generate_content(model=self.model_id, contents=prompt).text

    def send_message(self, message: str) -> str:
        return self.chat.send_message(message).text
