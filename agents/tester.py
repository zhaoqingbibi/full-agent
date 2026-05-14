from utils.llm import llm
from utils.prompts import TEST_PROMPT


def test_agent(code: str):

    prompt = TEST_PROMPT.format(code=code)

    result = llm.invoke(prompt)

    return result.content