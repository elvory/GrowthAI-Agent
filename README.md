# GrowthAI-Agent

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)

**基于多 Agent 协作的智能用户增长与营销优化探索项目**

> 状态：探索性原型。四个 Agent 的串行闭环已可运行，正在完善中；暂无真实业务数据验证，效果指标待后续实验补充。

---

## 项目结构

四个专业 Agent 串行协作：数据洞察 → 策略制定 → 创意生成 → 效果优化。

```text
用户数据 ──► DataInsightAgent ──► StrategyAgent ──► CreativeAgent ──► OptimizationAgent
                增长洞察            渠道策略          营销内容          优化与 A/B 建议
```

| 模块 | 职责 |
| --- | --- |
| `agents/data_insight_agent.py` | 分析用户数据与市场趋势，输出增长洞察（JSON） |
| `agents/strategy_agent.py` | 基于洞察制定多渠道增长策略 |
| `agents/creative_agent.py` | 按策略生成营销内容（标题 + 正文 + CTA） |
| `agents/optimization_agent.py` | 给出内容优化与 A/B 测试建议 |
| `tools/` | 数据分析与 A/B 内容草案工具 |
| `main.py` | 串行编排四个 Agent，输出 `campaign_result.json` |

基于 LangChain（`ChatPromptTemplate | ChatOpenAI`）实现，各 Agent 独立温度参数。

---

## 快速开始

```bash
# 1. 克隆项目
git clone https://github.com/elvory/GrowthAI-Agent.git
cd GrowthAI-Agent

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置密钥
cp .env.example .env   # 编辑 .env，填入 OPENAI_API_KEY

# 4. 运行示例
python main.py
```

运行后在当前目录生成 `campaign_result.json`，包含洞察、策略、内容与优化建议。

## 测试

```bash
python -B -m unittest discover -s tests -v
```

## 后续计划

- [ ] 用 LangGraph 重构编排，支持条件分支与迭代回路
- [ ] 接入真实数据分析工具，替换模拟数据
- [ ] 结构化输出校验与失败重试
- [ ] 小规模真实实验，记录可复现的效果数据
