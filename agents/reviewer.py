from utils.llm import llm
from utils.prompts import REVIEW_PROMPT


def review_agent(code: str):

    prompt = REVIEW_PROMPT.format(code=code)

    result = llm.invoke(prompt)

    return result.content