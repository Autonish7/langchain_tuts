from dotenv import load_dotenv
from os import environ as env

load_dotenv()
api_key = env.get('OPENAI_SECRET_KEY')
print(api_key)