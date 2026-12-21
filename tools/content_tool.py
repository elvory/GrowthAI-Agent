def generate_ab_test_content(strategy: str, count: int = 3) -> list[str]:
    """根据策略生成 A/B 测试内容占位草案，供 CreativeAgent 进一步润色。"""
    return [
        f"【A/B 草案 {i + 1}】基于策略「{strategy[:50]}…」的测试文案，待创意 Agent 润色。"
        for i in range(count)
    ]
