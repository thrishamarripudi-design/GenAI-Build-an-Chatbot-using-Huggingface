from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

)
texts = [
    "Hello this is thrisha",
    "I am a learning GEn ai model",
    "It is very interesting to learn about Gen ai and its applications"
]



vector = embedding.embed_documents(texts)

print(vector)