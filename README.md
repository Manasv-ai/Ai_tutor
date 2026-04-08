# AI Tutor System

An AI-powered tutoring system that explains concepts, asks questions, evaluates answers, and provides feedback — simulating a real teacher.

---

## Features

- Topic explanation (age-appropriate)
- Question generation
- Answer evaluation
- Feedback with score
- Streamlit UI + CLI version
- Modular AI pipeline

---

## Architecture

The system follows a multi-step AI pipeline:

Input → Explanation → Questions → Answer → Evaluation → Feedback

Each step is handled using separate LLM calls to ensure:
- better control
- modularity
- reduced hallucination

---

## Tech Stack

- Python
- Groq API (LLM)
- Streamlit (UI)
- Prompt Engineering

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt