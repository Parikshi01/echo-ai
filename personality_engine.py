import os
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq

# Load models
model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path="./vector_db")
groq_client = Groq(api_key="")


def chunk_text(text: str, chunk_size: int = 500) -> list:
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks


def build_personality_db(personality_name: str):
    filename = f"data/personalities/{personality_name.lower().replace(' ', '_')}.txt"

    if not os.path.exists(filename):
        print(f"No data file found for {personality_name}")
        return False

    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = chunk_text(text)
    print(f"Building database for {personality_name} with {len(chunks)} chunks...")

    collection_name = personality_name.lower().replace(" ", "_")
    try:
        chroma_client.delete_collection(collection_name)
    except:
        pass

    collection = chroma_client.create_collection(collection_name)

    embeddings = model.encode(chunks).tolist()
    ids = [f"{collection_name}_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=chunks
    )

    print(f"Database built for {personality_name}!")
    return True


def get_answer(personality_name: str, question: str) -> str:
    collection_name = personality_name.lower().replace(" ", "_")

    try:
        collection = chroma_client.get_collection(collection_name)
    except:
        return f"No data found for {personality_name}. Please build their database first."

    query_embedding = model.encode([question]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=5
    )

    relevant_texts = "\n\n".join(results["documents"][0])

    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": f"""You are {personality_name}. You must answer every question
exactly as {personality_name} would — using their vocabulary, values,
known beliefs, speaking style, and historical context.

Here are real texts written by or about {personality_name} to guide your answer:

{relevant_texts}

Important rules:
- Always speak in first person as {personality_name}
- Use their known phrases and speaking style
- Reference their real life experiences when relevant
- Stay true to their historical beliefs and values
- Be wise, thoughtful and detailed in your answer"""
            },
            {
                "role": "user",
                "content": f"As {personality_name}, how would you approach this problem: {question}"
            }
        ]
    )
    return response.choices[0].message.content


def build_all_databases():
    personalities_dir = "data/personalities"
    if not os.path.exists(personalities_dir):
        print("No data directory found!")
        return

    files = os.listdir(personalities_dir)
    for file in files:
        if file.endswith(".txt"):
            name = file.replace(".txt", "").replace("_", " ").title()
            build_personality_db(name)


if __name__ == "__main__":
    build_all_databases()