from langchain_core.prompts import PromptTemplate

explain_prompt = PromptTemplate(
    input_variables=["resume_data", "score"],
    template="""
Explain why this candidate received the score.

Resume Data:
{resume_data}

Score:
{score}

Give clear reasoning:
- Strengths
- Weaknesses
"""
)