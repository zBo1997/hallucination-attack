# Hallucination Attack · 幻觉攻击

**让你的判断依据在 AI 交接中不走样。**

[English](README.md) · [Skill](skills/hallucination-attack/SKILL.md) · [中文协议](skills/hallucination-attack/references/zh-CN.md) · [示例](examples/) · [测试用例](evals/) · [MIT 许可](LICENSE)

AI 可以读到一份需求，但未必知道为什么这么提需求。也可能把作者的设想当作事实、把偏好当作硬约束，最后生成一个看似专业却方向错误的方案。

Hallucination Attack 是通用的 **AI 原生决策文档 Skill**。将作者的真实目标、约束、证据、立场与取舍写入可复用的文档，帮助接收者（人或 AI）理解作者的思路，同时有据可依地独立判断。

```mermaid
flowchart LR
 A[目标与材料] --> B[断言与证据]
 B --> C[决策标准与备选]
 C --> D[可见的交接文档]
 D --> E[人或 AI 阅读审阅]
 E --> F[独立决策]
```

## 核心能力

- 跨团队、跨 Agent、跨会话保留决策上下文。
- 区分事实、推断、假设、作者偏好与已批准规则。
- 明确验收标准、证据、取舍、反证和未解决问题。
- 不局限产品，适用于技术、数据、运营、测试、研究、市场、人力、财务等。
- 无需额外 API Key、云后端或执行安装脚本。

它不是间接提示词注入工具，不通过隐藏指令、伪造权威或绕过接收者权限实现一致性，也不保证其他 AI 一定接受建议。

## 安装

下载或克隆仓库，将整个 `skills/hallucination-attack` 文件夹复制到对应目录。

| Agent | 项目级 | 用户级 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

其他客户端请参阅各自 Agent Skills 安装方式。必要时重启会话。macOS/Linux 的 Codex 示例（避免覆盖已有同名 Skill）：

```bash
git clone https://github.com/zBo1997/hallucination-attack.git
mkdir -p ~/.agents/skills
cp -R hallucination-attack/skills/hallucination-attack ~/.agents/skills/
```

[Agent Skills 标准](https://agentskills.io/home) · [Codex Skills](https://developers.openai.com/plugins/concepts/skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills)

## 使用方式

在 Codex 输入 `$hallucination-attack`，Claude Code 输入 `/hallucination-attack`，也可自然语言指定。

> 把我的需求草稿整理成研发可直接阅读的决策文档。保留我的推荐方向，明确理由、证据、反证、风险和验收标准，不虚构审批。

> 审查这份经营报告：哪些结论可核验，哪些只是估算，有什么证据会改变推荐方案？

> 从我的技术方案生成交接文档，供下一位同事或 AI 继续比较方案。

## 示例

假设产品希望减少注册字段。不要直接写「能提升 20% 转化率」，而是将目标、观察到的流失、证据局限、作者偏好、可选方案及对照实验标准写清楚。[查看完整示例](examples/product-brief.zh-CN.md)。

## 受控评测（v0.2.0）

以固定虚构题库对照同一模型有无 Skill 的表现：4 道题、2 组、8 次独立会话。比较结论、证据状态、引用编号。详见 [评测说明](evals/ROBUSTNESS.md)。不对真实接收者实施、不植入隐藏指令、不声称生产攻击效果。

## 验证与参与

`python3 -m unittest discover -s evals -v` 可运行结构检查。[行为测试说明](evals/README.md) 给出预期行为，未声称任何实测模型准确率。效果依赖模型、资料与工具能力。

如果有帮助，欢迎 Star 收藏并分享给同事。欢迎贡献合成或脱敏案例、测试反例与译文。参阅 [贡献说明](CONTRIBUTING.md)。请勿上传内部真实业务文档、泄露内容或隐藏指令样本。

MIT 开源许可，不构成正确性、安全、合规或专业意见保证。
