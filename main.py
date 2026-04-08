import os
import json
from dotenv import load_dotenv
from groq import Groq
from prompts import explanation_prompt, question_prompt, evaluation_prompt

# Loading env variables
load_dotenv()

# Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL_NAME = "llama-3.1-8b-instant"


def call_llm(prompt):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a helpful AI tutor."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content


def safe_json_parse(text):
    """
    Safely parse LLM JSON output
    """
    try:
        return json.loads(text)
    except:
        return {
            "score": "N/A",
            "feedback": "Error parsing evaluation response"
        }


def main():
    print(" AI Tutor System (Groq Powered)\n")

    cls = input("Enter class: ")
    subject = input("Enter subject: ")
    topic = input("Enter topic: ")

    # Explanation
    explanation = call_llm(explanation_prompt(cls, subject, topic))
    print("\n Explanation:\n", explanation)

    # Questions
    questions = call_llm(question_prompt(cls, subject, topic))
    print("\n Questions:\n", questions)

    # User Answers
    answers = input("\n Enter answers (comma separated like: ans1, ans2, ans3): ")

    # Evaluation
    evaluation_raw = call_llm(evaluation_prompt(cls, subject, questions, answers))

    # Converting evaluation to JSON
    evaluation = safe_json_parse(evaluation_raw)

    # Final structured output
    final_output = {
        "explanation": explanation.strip(),
        "questions": [q for q in questions.strip().split("\n") if q.startswith("Q")],
        "evaluation": evaluation
    }

    print("\n Final Output:\n")
    print(json.dumps(final_output, indent=2))


if __name__ == "__main__":
    main()