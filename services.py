from google import genai

class AIService:
    def __init__(self):
        self.Client = genai.Client()
        
    
    def ganarate_reply(self,prompt):
        response = self.Client.models.ganarate_content(
            model = "genimi-2.5-flash",contents = prompt
        )
        return response.txt    