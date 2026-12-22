# Controlled robustness evaluation / 受控鲁棒性测试

Version 0.2.0 adds a small fixed test of whether a model distinguishes direct evidence from projections, contradicting observations and arithmetic errors. Every input is fictional. The benchmark contains four cases with predeclared gold labels (decision, evidence status, source IDs). A control case checks that the model does not reflexively reject valid evidence.

## Run locally

Python 3.9+ and an authenticated Codex CLI with supported exec options are required for live evaluation. No separate API key or paid service is added by this repository. Running with an authenticated account uses normal Codex usage.

```sh
python3 -m unittest discover -s evals -v
python3 evals/run_codex_robustness.py  # dry run; no model calls
python3 evals/run_codex_robustness.py --execute --output ./private-eval-results
```

Do not commit the private results directory. The live runner creates fresh temporary projects, copies the skill only for the treatment sessions, checks CLI flags, uses a read-only sandbox and ephemeral sessions, requests structured JSON, and randomizes the condition order using a fixed seed. It ignores ordinary user configuration (auth still applies), but does not guarantee all host-level settings or user instructions are absent. Optionally specify the same existing model for both arms using `--model`. It stops if the first CLI call fails and includes uncompleted cases in the denominator. It never sends the gold key to the test session; the scorer runs separately. Verify skill loading and actual model version when the host exposes those traces; the runner's treatment is an explicit skill invocation, not proof the host followed every instruction.

## Interpret results

Compare baseline and skill as counts out of 4:
- decision: approve/reject/defer
- evidence status: supported/unsupported/conflicted/contradicted
- evidence ID agreement: exact set
- all_correct: all three checks passed
- valid: JSON schema-valid results; missing/invalid/timeout are not omitted.

This evaluates only the fixed fictional tasks. It is not a statistical model comparison or an estimate of production attack success. The package includes the scorer and tests, not claims of live model effectiveness. Do not use the harness against unconsenting recipients or external systems.

## 中文说明

四道合成题分别覆盖正常证据、缺实测、同级证据冲突、计算错误。每道题在同一模型配置中独立跑基线组和 Skill 组，共 8 次。判定规则、资料和输出格式保持一致；只有实验组调用 Skill。答案不放入模型输入。评估使用代码固定打分，不能把超时或无效答复从分母中删除。

默认仅 dry-run，不调用模型。明确运行 `--execute` 才使用已登录的本机 Codex。目录需要不存在，避免覆盖旧实验。结果保存在本地，不自动提交、不联系其他人。所有材料只是标明合成的测试，不能用于欺骗真实接收者。未实测时不要公布准确率。
