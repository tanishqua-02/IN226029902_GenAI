from prompts.explain_prompt import explain_prompt
from chains.mock_llm import MockLLM

llm = MockLLM()

def explain_chain(resume_data, score):
    prompt = explain_prompt.format(
        resume_data=resume_data,
        score=score
    )
    return llm.invoke(prompt)