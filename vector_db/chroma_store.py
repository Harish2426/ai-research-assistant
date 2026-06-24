import chromadb
from tools.embeddings import create_embedding

client = chromadb.PersistentClient(path="vector_db")

collection = client.get_or_create_collection(
    name="documents"
)

def add_chunks(chunks):
    for i, chunk in enumerate(chunks):
        collection.add(
            ids=[str(i)],
            embeddings=[create_embedding(chunk).tolist()],
            documents=[chunk]
        )

def search_chunks(query, n_results=3):
    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results
    )

    return results["documents"][0]