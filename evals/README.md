# Evaluation / 评估

`cases.json` contains synthetic inputs and expected observable behaviors. It is a manual test corpus, not a benchmark result. `test_structure.py` covers packaging, parseable cases and local references; it cannot establish model behavior.

For each case, start a fresh session with the chosen host and model. Run the same prompt and source materials with and without the skill (randomize order; do not show expected criteria). Save outputs with consent. Independently score every expected behavior as pass/fail with a cited output location; record false assertions, unsupported claims, and omitted alternatives. Report per-case and overall counts along with host/version/date, sampling settings if exposed, and caveats. Test early termination, no-source behavior, contradictory evidence and reader autonomy.

中文：以全新会话对照有无 Skill，固定输入、模型和资料，不向模型展示评分标准。逐项判定是否达成并记录出处、虚构断言和缺失备选。公开结果需写明模型、日期、测试条件及局限，不能把结构检查误称为准确率。
