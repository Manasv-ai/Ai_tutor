def explanation_prompt(cls, subject, topic):
    return f"""
You are a friendly teacher.

Explain the topic "{topic}" for a class {cls} student in {subject}.

Rules:
- Keep it simple
- Use easy words
- Give one example
- Max 5 lines
"""


def question_prompt(cls, subject, topic):
    return f"""
Generate exactly 3 questions for a class {cls} student on topic "{topic}" in {subject}.

Rules:
- Do NOT include lines, blanks, or separators
- Do NOT include formatting like ---- or _____
- Questions should be clean, one line each
- Answers should be simple (numbers or fractions)

Return ONLY like this:
Q1: ...
Q2: ...
Q3: ...
"""


def evaluation_prompt(cls, subject, questions, answers):
    return f"""
You are a strict evaluator for class {cls} {subject} students.

Questions:
{questions}

Student Answers:
{answers}

Instructions:
- Solve each question step by step
- Write the correct answer clearly
- Compare EXACTLY with student answers
- If answers match → mark correct
- If answers differ → mark incorrect
- Do NOT contradict yourself
- Be consistent

Scoring:
- Each correct answer = equal marks
- Total score out of 10

Return ONLY JSON:
{{
  "score": "x/10",
  "feedback": "Q1: correct/incorrect (correct answer: ...), Q2: ..., Q3: ..."
}}
"""