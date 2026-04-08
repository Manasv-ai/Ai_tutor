import streamlit as st
import os
import json
from dotenv import load_dotenv
from groq import Groq
from prompts import explanation_prompt, question_prompt, evaluation_prompt

load_dotenv()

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
    try:
        return json.loads(text)
    except:
        return {
            "score": "N/A",
            "feedback": "Error parsing evaluation response"
        }


st.title(" AI Tutor System")

cls = st.selectbox("Select Class", ["5", "8", "10"])
subject = st.selectbox("Select Subject", ["maths", "science"])
topic = st.text_input("Enter Topic")


# STEP 1: Generate Lesson
if st.button("Generate Lesson"):
    st.session_state.explanation = call_llm(explanation_prompt(cls, subject, topic))
    st.session_state.questions = call_llm(question_prompt(cls, subject, topic))


# SHOW if exists
if "explanation" in st.session_state:
    st.subheader(" Explanation")
    st.write(st.session_state.explanation)

if "questions" in st.session_state:
    st.subheader(" Questions")
    st.write(st.session_state.questions)


# STEP 2: Answer Input
if "questions" in st.session_state:
    answers = st.text_input("Enter answers (comma separated)")


    # STEP 3: Evaluate
    if st.button("Evaluate"):
        evaluation_raw = call_llm(
            evaluation_prompt(cls, subject, st.session_state.questions, answers)
        )

        evaluation = safe_json_parse(evaluation_raw)

        st.subheader(" Evaluation")
        st.json(evaluation)