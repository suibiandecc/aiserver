import sys, os, json
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag.retrieve import search

total = hit1 = hit3 = 0
for line in open("data/testset.jsonl", encoding="utf-8"):
    it = json.loads(line)
    q = it["question"]
    exp = it.get("expected_sources") or []
    hits = search(q, top_k=5, threshold=0.1)
    ids = [h["meta"].get("chunk_id") for h in hits]
    total += 1
    if any(e in ids for e in exp):
        hit3 += 1
        if ids and ids[0] in exp:
            hit1 += 1
    else:
        print("MISS:", q, "expect", exp, "got", ids)

print("total", total, "top1", round(hit1/total,3), "top3", round(hit3/total,3))