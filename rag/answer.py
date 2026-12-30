import os
from dotenv import load_dotenv
from rag.retrieve import search

load_dotenv()

def answer(question: str):
    hits = search(question, top_k=3, threshold=0.35)
    if not hits:
        return {"answer": "未检索到可靠依据，请咨询院内工作人员。", "sources": []}

    context = "\n".join([f"[{i+1}] {h['content']}" for i, h in enumerate(hits)])
    sources = [h["meta"] for h in hits]

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return {
            "answer": f"根据院内资料：\n{context}\n以上信息仅供参考，不构成诊疗建议。",
            "sources": sources
        }

    from openai import OpenAI
    client = OpenAI(api_key=api_key, base_url=os.getenv("OPENAI_BASE_URL"))
    resp = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),
        messages=[{
            "role": "user",
            "content": f"只依据给定资料回答，标注引用编号，不得编造：\n{context}\n问题：{question}"
        }],
        temperature=0.2
    )
    return {"answer": resp.choices[0].message.content, "sources": sources}