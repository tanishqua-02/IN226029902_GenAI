class MockLLM:
    def invoke(self, input_data):
        text = str(input_data)

        # Extraction logic
        if "Extract the following" in text:
            return type("obj", (), {
                "content": """{
"skills": ["Python", "Machine Learning", "NLP"],
"experience": "3 years",
"tools": ["TensorFlow", "Pandas"]
}"""
            })

        # Matching logic
        elif "Compare the resume" in text:
            return type("obj", (), {
                "content": """{
"match_percentage": "85%",
"missing_skills": []
}"""
            })

        # Scoring logic
        elif "assign a score" in text.lower():
            return type("obj", (), {
                "content": "Score: 88"
            })

        # Explanation logic
        else:
            return type("obj", (), {
                "content": "Candidate has strong ML and NLP experience with relevant tools."
            })