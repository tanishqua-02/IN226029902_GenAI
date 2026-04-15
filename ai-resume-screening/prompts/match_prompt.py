from langchain_core.prompts import PromptTemplate

match_prompt = PromptTemplate(
    input_variables=["resume_data", "job_description"],
    template="""
Compare the resume data with the job description.

Resume:
{resume_data}

Job Description:
{job_description}

Return matching percentage and missing skills.

Output JSON:
{{
  "match_percentage": "",
  "missing_skills": []
}}
"""
)