from utils.llm import llm
from utils.prompts import REFACTOR_PROMPT


def refactor_agent(code: str):

    prompt = REFACTOR_PROMPT.format(code=code)

    result = llm.invoke(prompt)

    return result.content