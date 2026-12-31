import json, os, glob
from sentence_transformers import SentenceTransformer
import chromadb

MODEL_PATH = r"E:\models\bge-small-zh-v1.5"
model = SentenceTransformer(MODEL_PATH)
client = chromadb.PersistentClient(path="./data/chroma")
col = client.get_or_create_collection("hospital_kb")

items = []

# FAQ / kb.json
kb = json.load(open("data/kb.json", encoding="utf-8"))
for x in kb:
    items.append({
        "id": x["chunk_id"],
        "title": x["title"],
        "content": x["content"],
        "source_url": x["source_url"],
        "updated_at": x["updated_at"],
        "category": x["category"]
    })

# docs
for path in sorted(glob.glob("data/docs/*.md")):
    doc_id = os.path.basename(path).replace(".md", "")
    text = open(path, encoding="utf-8").read().strip()
    items.append({
        "id": doc_id,
        "title": doc_id,
        "content": text,
        "source_url": "https://www.whuh.com/",
        "updated_at": "2026-12-31",
        "category": "文档"
    })

for item in items:
    emb = model.encode(item["content"]).tolist()
    col.add(
        ids=[item["id"]],
        embeddings=[emb],
        documents=[item["content"]],
        metadatas=[{
            "id": item["id"],
            "chunk_id": item["id"],
            "title": item["title"],
            "source_url": item["source_url"],
            "updated_at": item["updated_at"],
            "category": item["category"]
        }]
    )
print("index built:", len(items))