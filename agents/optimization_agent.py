from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class OptimizationAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.3)

    def optimize(self, contents: str) -> str:
        prompt = ChatPromptTemplate.from_template(
            """你是增长优化专家。针对以下营销内容，给出可执行的优化建议：
            1. 每条内容的主要问题与改进方向；
            2. 建议的 A/B 测试变量与观察指标；
            3. 下一轮迭代的优先级排序。

            营销内容：
            {contents}
            """
        )
        chain = prompt | self.llm
        return chain.invoke({"contents": contents}).content
