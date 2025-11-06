class SystemPrompts:
    keyword_prompt = "You are a helpful assistant that extracts keywords. Provide only the comma-separated list of keywords."

class AIPrompts:
    keyword_prompt = "Extract the top {num_keywords} most relevant keywords from the following text, and list them separated by commas:\n\n{text}"
    summary_prompt = "Summarize this text so it is easier to understand: \n\n{text}"
    # question_prompt = "Generate {num_questions} four answer questions about: \"{text}\". At the end reveal the correct answers."
    mcq_prompt2 = """Generate exactly {num_questions} multiple-choice questions based on the following text. 
Each question must have 4 options and a single correct answer.
Ensure the output is a single, valid JSON array of objects.

Text:
---
{text}
---

Output example:
```json
[
    {
        "question": "What is the largest planet in our solar system?",
        "options": [
            "Earth",
            "Mars",
            "Jupiter",
            "Saturn"
        ],
        "correct_answer": "Jupiter"
    }
]
```"""
    mcq_prompt = """Generate exactly {num_questions} multiple-choice questions based on the following text. 
Each question must have 4 options and a single correct answer.
Ensure the output is a single, valid JSON array of objects.

Text:
---
{text}
---
"""
