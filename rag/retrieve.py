from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer(r"E:\models\bge-small-zh-v1.5")
client = chromadb.PersistentClient(path="./data/chroma")
col = client.get_collection("hospital_kb")

def search(query: str, top_k: int = 3, threshold: float = 0.35):
    emb = model.encode(query).tolist()
    res = col.query(query_embeddings=[emb], n_results=top_k)
    docs = res["documents"][0]
    metas = res["metadatas"][0]
    dists = res["distances"][0]
    out = []
    for d, m, dist in zip(docs, metas, dists):
        score = 1 - dist
        if score >= threshold:
            out.append({"content": d, "meta": m, "score": score})
    return out