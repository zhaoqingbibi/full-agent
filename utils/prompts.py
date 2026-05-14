REVIEW_PROMPT = '''
你是高级代码审查专家。

请分析以下代码：

{code}

输出：
1. Bug
2. 性能问题
3. 安全问题
4. 可维护性问题
5. 重构建议
'''

TEST_PROMPT = '''
请为以下 Python 代码生成 pytest 单元测试：

{code}
'''

REFACTOR_PROMPT = '''
请重构以下代码：

{code}

要求：
1. 提高可读性
2. 添加类型注解
3. 保持功能一致
'''