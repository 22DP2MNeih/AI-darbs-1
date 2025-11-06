# AI-darbs-1

# 📚 Text Analyzer and Quiz Generator (CLI)

This is a command-line interface (CLI) Python application that uses **Large Language Models (LLMs)** to process text from any user-provided `.txt` file. It automatically generates a summary, extracts key terms, and creates multiple-choice questions (MCQs) for study or review.

The program uses the Hugging Face Inference API and the Hugging Face Router for its NLP capabilities.

## ✨ Features

The application provides three core text analysis and generation features:

1.  **Text Summarization:** Generates a concise summary of the input text using a **BART** model (`facebook/bart-large-cnn`).
2.  **Keyword Extraction:** Extracts a user-specified number of the most important keywords (5-10) using a powerful LLM (`openai/gpt-oss-20b:together`).
3.  **Multiple-Choice Question (MCQ) Generation:** Generates a user-specified number of 4-answer MCQs (up to 5) directly from the text, providing the question, options, and the correct answer.

## ⚙️ Setup and Installation

Follow these steps to get the project running locally.

### 1. Prerequisites

You need **Python 3.8+** installed on your system.

### 2. Clone the Repository

```bash
git clone [https://github.com/your-username/your-repo-name](https://github.com/your-username/your-repo-name)
cd your-repo-name
pip install -r requirements.txt
```
## User Interaction Example
The program will guide you through a series of prompts. It includes robust input checking and will prompt you again if you enter an invalid file path, a non-numeric value, or a number outside the allowed range.

### Enter File Path:

Welcome to my summeriser and question generator!
Enter the path to your .txt file: C:\Users\text_file.txt
Summary Output:

Started summary of the text!
Text summary:
[The generated summary will appear here...]

### Keyword Generation:

Keyword Input (Range Check: 5-10):

How many keywords to generate: 
Please input a number 5 - 10: 8

Extracting 8 keywords using Hugging Face model (openai/gpt-oss-20b:together)...
Extracted Keywords: keyword1, keyword2, keyword3, ...
MCQ Input (Range Check: 0-5):

### Multi Choice Question Generation

How many 4-answer multiple-choice questions would you like to generate from the text? (Enter a number)
Please input a number 0 - 5: 2

Generating 2 multiple-choice questions using the model: openai/gpt-oss-20b:together...
Successfully generated 2 questions.

--- Question 1 ---
Q: ...
       A. ...
Correct Answer: ...

### Image Of Running it

Here is output I got and all the user checks are also shown there.

![alt text](image.png)

## What each file does?

Here is a high level explonation of what things eah file has

| File Name | Description | Key Responsibilities |
| :--- | :--- | :--- |
| **Main.py** | Main Entry Point | Controls the application flow and initializes the API client. |
| **AI\_functions.py** | API Logic | Contains the functions for `summarize_text`, `get_keywords`, and `generate_mcq_questions`. Handles API calls using `requests` and the `openai` SDK. |
| **User\_output.py** | I/O & Validation | Manages all command-line user prompts, output formatting, and **robust input validation** (file checks, number range checks). |
| **Prompts.py** | LLM Prompts | Stores the system and user prompt templates used to instruct the LLMs for summarization, keywords, and JSON-formatted MCQ output. |
