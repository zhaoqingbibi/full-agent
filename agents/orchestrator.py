from agents.reviewer import review_agent
from agents.refactor import refactor_agent
from agents.tester import test_agent


class CodingOrchestrator:

    def run(self, code: str):

        review_result = review_agent(code)

        refactor_result = refactor_agent(code)

        test_result = test_agent(code)

        return {
            "review": review_result,
            "refactor": refactor_result,
            "tests": test_result
        }