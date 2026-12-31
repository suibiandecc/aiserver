# 知识库原始数据说明

## 数据来源
- 医院：华中科技大学同济医学院附属协和医院公开信息
- 医保口径：武汉市医疗保障局公开口径
- 版本年份：2026
- 获取途径：医院官网、医保局公开页面
- 许可：公开可引用，仅用于就医指引演示

## 目录
- docs/：30篇原始文档（md）
- source_list.csv：30篇来源清单
- faq_100.json：100条FAQ原始数据
- kb.json：入库用合并数据
- testset.jsonl：30条测试问答集
- out_of_scope.jsonl：10条超纲/干扰问题
- make_docs.py / make_faq.py / make_testsets.py：生成脚本

## 构建方式
1. python scripts/make_docs.py
2. python scripts/make_faq.py
3. Copy-Item data/faq_100.json data/kb.json -Force
4. python rag/build_index.py

## 合规声明
所有数据为公开资料或自建虚构数据，不含真实患者姓名、身份证、手机号、病历号、检验单原件。