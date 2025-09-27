from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

documents = [
    "delhi is capital of India.",
    "I want to have a daughter who play sports.",
    "India is going to beat Pakistan in next match"
]

result = embedding.embed_documents(documents)

print(str(result))