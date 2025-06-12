import os
import openai

class Agent:    
    def __init__(self, system = "", model="l2-o3-mini"):
        self.messages = []
        if system:
            self.messages.append({"role": "system", "content": system})
        
        self.model = model
        
        self.client = openai.OpenAI(
            api_key=os.getenv("API_KEY"),
            base_url=os.getenv("BASE_URL")
        )
    
    def __call__(self, message):
        self.messages.append({"role": "user", "content": message})
        result = self.execute()
        self.messages.append({"role": "assistant", "content": result})
        return result
    
    def execute(self):
        completion = self.client.chat.completions.create(
            model = self.model,
            messages = self.messages,
            )
        
        return completion.choices[0].message.content
    