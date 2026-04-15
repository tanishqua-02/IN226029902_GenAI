from langchain_core.prompts import PromptTemplate

extract_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
Extract the following from the resume:

1. Skills
2. Experience (years)
3. Tools/Technologies

Rules:
- Only extract what is explicitly mentioned
- Do NOT assume anything

Resume:
{resume}

Output in JSON format:
{{
  "skills": [],
  "experience": "",
  "tools": []
}}
"""
)