from alith import Agent
import os
from dotenv import load_dotenv 
# Load environment variables from .env file
load_dotenv()
api_key=os.getenv('GROQ_API_KEY')
agent = Agent(
    model="llama3-70b-8192",# You can use another llama models too
    api_key=api_key,   
    base_url="https://api.groq.com/openai/v1",

)

response = agent.prompt("WHO IS THE PRESIDENT OF THE UNITED STATES?")
print(response)