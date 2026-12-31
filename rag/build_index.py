import json
from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer(r"E:\models\bge-small-zh-v1.5")
client = chromadb.PersistentClient(path="./data/chroma")
col = client.get_or_create_collection("hospital_kb")

kb = json.load(open("data/kb.json", encoding="utf-8"))
for item in kb:
    emb = model.encode(item["content"]).tolist()
    col.add(
        ids=[item["chunk_id"]],
        embeddings=[emb],
        documents=[item["content"]],
        metadatas=[{
            "id": item["id"],
            "chunk_id": item["chunk_id"],
            "title": item["title"],
            "source_url": item["source_url"],
            "updated_at": item["updated_at"],
            "category": item["category"]
        }]
    )
print("index built:", len(kb))