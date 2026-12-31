import json

fixes = {
"怎么挂号": ["faq041", "whxh_011"],
"可以退号吗": ["faq044", "whxh_014"],
"医保怎么报销": ["faq076", "faq084", "whxh_017"],
"轮椅在哪借": ["faq091", "whxh_029"],
"地铁怎么到": ["faq093", "whxh_030"],
"抽血后多久出报告": ["faq062", "whxh_012", "whxh_013"],
"怎么查费用明细": ["faq083", "whxh_016"],
"医保电子凭证能用吗": ["faq087", "faq081", "whxh_017"],
"投诉找谁": ["faq098", "whxh_028"],
"异地就医怎么备案": ["faq077", "whxh_018"],
}

rows = []
for line in open("data/testset.jsonl", encoding="utf-8"):
    it = json.loads(line)
    if it["question"] in fixes:
        it["expected_sources"] = fixes[it["question"]]
        it.pop("expected_source", None)
    else:
        it["expected_sources"] = [it.get("expected_source")]
        it.pop("expected_source", None)
    rows.append(it)

with open("data/testset.jsonl", "w", encoding="utf-8") as f:
    for x in rows:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("fixed", len(rows))