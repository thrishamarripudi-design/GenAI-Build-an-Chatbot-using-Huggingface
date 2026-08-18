from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-large',
    dimensions=64
)

texts = [
    "Hello this is thrisha",
    "I am a learning Gen ai model",
    "It is very interesting to learn about Gen ai and its applications"
]

vector = embeddings.embed_documents(texts)

print(vector)