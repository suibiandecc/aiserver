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

from tools.mock_tools import triage_recommend, query_schedule, book_appointment, query_report

@app.post("/agent")
def agent(req: ChatReq):
    text = req.text
    if any(k in text for k in ["胸痛", "意识障碍", "大出血", "剧烈腹痛", "严重外伤", "孕产妇急症"]):
        return {"action": "red_flag", "reply": "请立即就医或拨打120", "trace_id": "demo-redflag"}
    if "报告" in text:
        return {"action": "tool_call", "tool": "query_report", "result": query_report(), "trace_id": "demo-report"}
    if "挂" in text and ("科" in text or "号" in text):
        return {"action": "tool_call", "tool": "query_schedule", "result": query_schedule("心内科", "明天"), "trace_id": "demo-schedule"}
    if "胸闷" in text or "心慌" in text:
        return {"action": "tool_call", "tool": "triage_recommend", "result": triage_recommend(text), "trace_id": "demo-triage"}
    return answer(req.text)
