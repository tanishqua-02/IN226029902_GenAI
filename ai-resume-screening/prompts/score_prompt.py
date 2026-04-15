from langchain_core.prompts import PromptTemplate

score_prompt = PromptTemplate(
    input_variables=["match_data"],
    template="""
Based on the match data, assign a score between 0-100.

Match Data:
{match_data}

Rules:
- Higher match = higher score
- Be realistic

Output:
Score: <number>
"""
)