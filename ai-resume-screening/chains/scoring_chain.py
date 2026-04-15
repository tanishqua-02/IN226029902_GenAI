from prompts.score_prompt import score_prompt
from chains.mock_llm import MockLLM

llm = MockLLM()

def score_chain(match_data):
    prompt = score_prompt.format(match_data=match_data)
    return llm.invoke(prompt)