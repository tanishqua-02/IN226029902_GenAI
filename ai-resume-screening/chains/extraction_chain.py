from prompts.extract_prompt import extract_prompt
from chains.mock_llm import MockLLM

llm = MockLLM()

def extract_chain(resume):
    prompt = extract_prompt.format(resume=resume)
    return llm.invoke(prompt)