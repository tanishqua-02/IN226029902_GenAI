from prompts.match_prompt import match_prompt
from chains.mock_llm import MockLLM

llm = MockLLM()

def match_chain(resume_data, job_description):
    prompt = match_prompt.format(
        resume_data=resume_data,
        job_description=job_description
    )
    return llm.invoke(prompt)