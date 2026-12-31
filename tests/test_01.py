import json, sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag.retrieve import search

for line in open("data/testset.jsonl", encoding="utf-8"):
    it = json.loads(line)
    hits = search(it["question"], top_k=3, threshold=0.35)
    ids = [h["meta"].get("chunk_id") for h in hits]
    print(it["question"], "| expect:", it["expected_source"], "| got:", ids)