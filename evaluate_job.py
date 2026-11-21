import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def evaluate_job(description: str) -> dict:
    response = client.responses.create(
        model="gpt-5-mini",
        instructions="""
        You are screening job postings for a candidate.

        The candidate wants to avoid:
        - More than 10% travel
        - People management responsibilities
        - Cultures that glorify overwork
        - Building bespoke software for individual customers
        - Being part of a sales team

        Return a JSON object with exactly three fields:
        - verdict: PASS, FAIL_SOFT, or REVIEW
        - reason: a brief explanation of your judgment
        - evidence: an exact quote from the posting that
          supports your concern, or null if none exists

        Prefer REVIEW over FAIL_SOFT when evidence is ambiguous.
        Do not invent evidence.
        Return only valid JSON.
        """,
        input=description,
    )

    return json.loads(response.output_text)