from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

documents = [
    "delhi is capital of India.",
    "I want to have a daughter who play sports.",
    "India is going to beat Pakistan in next match"
]

result = embedding.embed_documents(documents)

print(str(result))