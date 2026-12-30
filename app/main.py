from fastapi import FastAPI
from pydantic import BaseModel
from rag.answer import answer
import json, time, uuid

app = FastAPI()

class ChatReq(BaseModel):
    session_id: str | None = None
    text: str

@app.post("/chat")
def chat(req: ChatReq):
    trace_id = str(uuid.uuid4())
    t0 = time.time()
    res = answer(req.text)
    log = {
        "trace_id": trace_id,
        "session_id": req.session_id or trace_id,
        "question": req.text,
        "answer": res["answer"],
        "sources": res["sources"],
        "latency": round(time.time() - t0, 3)
    }
    with open("logs/trace.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log, ensure_ascii=False) + "\n")
    return {**res, "trace_id": trace_id}