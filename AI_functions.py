import os
import requests
import json
from dotenv import load_dotenv
from User_output import *
from Prompts import *

# Get API key from environment variable
script_dir = os.path.dirname(os.path.abspath(__file__))
dotenv_path = os.path.join(script_dir, '.env')

# Step 2: Try loading the .env file
load_success = load_dotenv(dotenv_path)

SUMMARY_MODEL = "facebook/bart-large-cnn"  # summarization model
HF_MODEL_NAME = "openai/gpt-oss-20b:together" 
API_URL = f"https://router.huggingface.co/hf-inference/models/{SUMMARY_MODEL}"

HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

if not HUGGINGFACE_API_KEY:
    print(ErrorOutputs.enviorment_variable_incorrect.format(var="HUGGINGFACE_API_KEY"))
    exit(1)



def get_keywords(text, num_keywords, client):
    prompt = AIPrompts.keyword_prompt.format(num_keywords=num_keywords, text=text)
    print(UserPrompts.key_word_extraction.format(num_keywords=num_keywords, model=HF_MODEL_NAME))

    try:
        response = client.chat.completions.create(
            # Use the model name recognized by the router endpoint
            model=HF_MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that extracts keywords. Provide only the comma-separated list of keywords."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3, 
        )

        # Display output
        keywords = response.choices[0].message.content
        print(UserPrompts.extracted_keywords.format(keywords=keywords))

    except Exception as e:
        # Rephrasing the error message to be more specific to the Router configuration
        print(ErrorOutputs.keyword_extraction_failed.format(e=e))


def summarize_text(text):
    headers = {
        "Authorization": f"Bearer {HUGGINGFACE_API_KEY}",
        "Content-Type": "application/json",
    }

    prompt = AIPrompts.summary_prompt.format(text=text)

    payload = {
        "inputs": prompt,
        "options": {"wait_for_model": True}
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
    except requests.RequestException as e:
        return ErrorOutputs.network_error.format(e=e)

    if response.status_code != 200:
        return ErrorOutputs.request_failed.format(status_code=response.status_code, text=response.text)

    data = response.json()

    # HF returns [{"summary_text": "..."}]
    if isinstance(data, list) and len(data) > 0:
        if "summary_text" in data[0]:
            return data[0]["summary_text"]

    return ErrorOutputs.unexpected_response_format.format(data=data)


def generate_mcq_questions(text, num_questions, client):
    """
    Generates x amount (user inputted) of 4-answer multiple-choice questions 
    based on the input text using the GPT-OSS model.
    """
    # The prompt instructs the model to generate the questions in a specific, parsable format (JSON)
    # This makes it easier to use the output later.
    prompt = AIPrompts.mcq_prompt.format(num_questions=num_questions, text=text)
    print(UserPrompts.mcq_generation.format(num_questions=num_questions, model=HF_MODEL_NAME))

    try:
        response = client.chat.completions.create(
            # Use the model name recognized by the router endpoint
            model=HF_MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that creates multiple-choice questions. Your output must be a single JSON list of objects, where each object has 'question', 'options' (a list of 4 answers), and 'correct_answer' (one of the options)."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7, # Higher temperature for more creative task like Q&A generation
        )

        # Display output
        raw_questions = response.choices[0].message.content
        
        # Attempt to parse the JSON output
        try:
            # The model might sometimes wrap the JSON in markdown code fences (```json...```)
            # This cleans up the response to get just the JSON string.
            if raw_questions.startswith("```json"):
                raw_questions = raw_questions.strip().replace("```json", "").replace("```", "").strip()
            
            mcq_questions = json.loads(raw_questions)
            print(UserPrompts.mcq_extracted.format(num_questions=len(mcq_questions)))
            
            # Print the questions in a user-friendly format
            for i, q in enumerate(mcq_questions):
                print(UserPrompts.question.format(question_num=i+1, question=q.get('question', 'N/A')))
                # print(f"\n--- Question {i+1} ---")
                # print(f"**Q: {q.get('question', 'N/A')}**")
                options = q.get('options', [])
                for j, option in enumerate(options):
                    print(UserPrompts.option.format(letter=chr(65+j), option=option))
                    # print(f"  {chr(65+j)}. {option}")
                print(UserPrompts.answer.format(answer=q.get('correct_answer', 'N/A')))
                # print(f"  **Correct Answer:** {q.get('correct_answer', 'N/A')}")
        
        except json.JSONDecodeError as json_e:
            print(ErrorOutputs.json_parsing_failed.format(e=json_e, raw_output=raw_questions))
        
    except Exception as e:
        print(ErrorOutputs.mcq_generation_failed.format(e=e))

# ... (Your existing main function, which needs updates) ...
