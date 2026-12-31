def triage_recommend(symptoms: str):
    red = ["胸痛", "意识障碍", "大出血", "剧烈腹痛", "严重外伤", "孕产妇急症"]
    if any(k in symptoms for k in red):
        return {"red_flag": True, "dept": "急诊", "confidence": 0.99, "basis": "命中红旗症状规则", "message": "请立即就医或拨打120"}
    if "胸闷" in symptoms or "心慌" in symptoms:
        return {"red_flag": False, "dept": "心内科", "confidence": 0.82, "basis": "症状与心内科常见主诉匹配", "message": "建议心内科门诊"}
    return {"red_flag": False, "dept": "全科门诊", "confidence": 0.60, "basis": "信息不足，建议全科初诊", "message": "建议全科门诊"}

def query_schedule(dept: str, date: str):
    return {"dept": dept, "date": date, "doctors": ["李医生", "王医生"], "slots": ["上午", "下午"]}

def book_appointment(dept: str, date: str, period: str):
    return {"appointment_id": "DEMO-001", "status": "预约成功", "dept": dept, "date": date, "period": period}

def query_report(report_type: str = "血常规"):
    return {"status": "已出", "report_type": report_type, "summary": "演示数据：部分指标待医生解读", "privacy_note": "仅演示数据，不涉及真实报告"}