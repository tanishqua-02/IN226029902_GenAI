from dotenv import load_dotenv
load_dotenv()

from chains.extraction_chain import extract_chain
from chains.matching_chain import match_chain
from chains.scoring_chain import score_chain
from chains.explanation_chain import explain_chain

def run_pipeline(name, resume, job_desc):

    print(f"\n===== {name} =====")

    extracted = extract_chain(resume)
    print("\nExtraction:", extracted.content)

    match = match_chain(extracted.content, job_desc)
    print("\nMatch:", match.content)

    score = score_chain(match.content)
    print("\nScore:", score.content)

    explanation = explain_chain(extracted.content, score.content)
    print("\nExplanation:", explanation.content)


if __name__ == "__main__":

    with open("data/strong_resume.txt") as f:
        strong = f.read()

    with open("data/average_resume.txt") as f:
        average = f.read()

    with open("data/weak_resume.txt") as f:
        weak = f.read()

    with open("data/job_description.txt") as f:
        job = f.read()

    run_pipeline("STRONG", strong, job)
    run_pipeline("AVERAGE", average, job)
    run_pipeline("WEAK", weak, job)