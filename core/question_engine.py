import random
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_question_from_bank(job_role, subcategory, previous_questions, question_bank):
    if job_role in question_bank and subcategory in question_bank[job_role]:
        all_questions = question_bank[job_role][subcategory]
        available = [q for q in all_questions if q not in previous_questions]
        if available:
            random.shuffle(available)
            return available[0]
    return None


def generate_question_ai(job_role, subcategory, question_number, previous_questions, experience_level):
    previous_text = "\n".join(previous_questions) if previous_questions else "None"

    if experience_level == "Beginner":
        difficulty_guide = "Ask simple, definition-based, beginner-friendly questions."
    else:
        difficulty_guide = "Ask advanced, scenario-based, in-depth technical questions."

    prompt = f"""You are a senior interviewer conducting a real {job_role} interview.
Topic: {subcategory}
Experience Level: {experience_level}
{difficulty_guide}
Generate question {question_number} of 10 about {subcategory}.
Previous questions (do NOT repeat): {previous_text}
Rules:
- ONE specific question only
- Natural interview tone
- Vary starters: "Can you explain", "How would you", "Tell me about", "Walk me through", "Describe", "Have you ever", "Give an example"
- Return only the question, no numbering
Question:"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()


def generate_question(job_role, subcategory, question_number, previous_questions, question_bank, experience_level="Beginner"):
    question = get_question_from_bank(job_role, subcategory, previous_questions, question_bank)
    if question:
        return question
    return generate_question_ai(job_role, subcategory, question_number, previous_questions, experience_level)


def evaluate_answer(job_role, subcategory, question, user_answer, experience_level="Beginner"):

    if experience_level == "Beginner":
        evaluation_guide = """You are evaluating a Beginner (beginner) candidate.
Evaluation rules for Beginner:
- Award full marks if the candidate shows basic understanding of the concept
- Do NOT penalize for missing advanced details
- A simple but correct answer deserves a score of 7-8
- Only give low scores if the answer is completely wrong or missing the core concept
- Model answer should be simple, clear, and beginner-friendly — NOT expert level
- Encourage the candidate in your feedback"""

    else:
        evaluation_guide = """You are evaluating an ADVANCED (experienced) candidate.
Evaluation rules for advanced:
- Expect detailed, technical, and comprehensive answers
- Penalize for missing important technical details
- Award high scores only for complete, well-explained answers
- Model answer should be detailed, technical, and expert level
- Be strict but fair in your evaluation"""

    prompt = f"""You are an expert {job_role} interviewer.
{evaluation_guide}

Question: {question}
Candidate Answer: {user_answer}
Experience Level: {experience_level}

Think step by step:
1. Is the core concept correct?
2. Is the level of detail appropriate for a {experience_level}?
3. What is missing based on their experience level?

Respond ONLY in this exact JSON format:
{{
    "score": <any integer from 0 to 10>,
    "feedback": "<2-3 sentences: what was good and what was missing based on {experience_level} level>",
    "model_answer": "<a {experience_level}-appropriate answer — simple and clear for Beginner, detailed and technical for advanced>"
}}
JSON only. No extra text."""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )
    raw = response.choices[0].message.content.strip()
    try:
        result = json.loads(raw)
        # Ensure score is integer 0-10
        result["score"] = max(0, min(10, int(result["score"])))
        return result
    except:
        return {
            "score": 5,
            "feedback": "Could not evaluate. Please try again.",
            "model_answer": "Please try again."
        }