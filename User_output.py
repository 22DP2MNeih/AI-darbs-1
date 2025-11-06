import os


class UserPrompts:
    welcome = "Welcome to my summeriser and question generator!"
    file_input = "Enter a file path!"
    summary_start = "\nStarted summary of the text!"
    key_word_input = "\nHow many keywords to generate: "
    summary_output = "Text summary:\n{summary}"
    key_word_extraction = "\nExtracting {num_keywords} keywords using Hugging Face model ({model})..."
    extracted_keywords = "\nExtracted Keywords: {keywords}"
    mcq_input = "\n\nHow many 4-answer multiple-choice questions would you like to generate from the text? (Enter a number)"
    mcq_generation = "Generating {num_questions} multiple-choice questions using the model: {model}..."
    mcq_extracted = "Successfully generated {num_questions} questions."
    question = "\n--- Question {question_num} ---\nQ: {question}"
    option = "\t{letter}. {option}"
    answer = "Correct Answer: {answer}"

    def get_file_text():
        while True:
            filepath = input("Enter the path to your .txt file: ").strip()
            if not os.path.isfile(filepath):
                print(ErrorOutputs.wrong_path.format(file_path=filepath))
                continue
            
            # Add error handling for file reading
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()
                    return text
            except Exception as e:
                print(ErrorOutputs.cant_read_file.format(e=e))
    
    def get_input_number(prompt="Please input a number{num_range}: ", range_min=None, range_max=None):
        if (range_min or range_min == 0) and (range_max or range_max == 0):
            prompt = prompt.format(num_range=f" {range_min} - {range_max}")
        elif range_min:
            prompt = prompt.format(num_range=f" at least {range_min}")
        elif range_max:
            prompt = prompt.format(num_range=f" not more than {range_max}")
        while True:
            try:
                num_keywords = int(input(prompt))
                if (range_min or range_min == 0) and (range_max or range_max == 0):
                    if range_min <= num_keywords <= range_max:
                        return num_keywords
                elif range_min:
                    if range_min <= num_keywords:
                        return num_keywords
                elif range_max:
                    if num_keywords <= range_max:
                        return num_keywords

                print(ErrorOutputs.num_not_in_range)
            except ValueError:
                print(ErrorOutputs.num_imput)
        

class ErrorOutputs:
    num_imput = "Please input a valid number!"
    num_not_in_range = "Please enter a number in the correct range!"
    wrong_path = "File {file_path} not found."
    cant_read_file = "Error reading file: {e}"
    enviorment_variable_incorrect = "Please set your {var} environment variable!"
    network_error = "Network error: {e}"
    request_failed = "Request failed ({status_code}): {response}"
    unexpected_response_format = "Unexpected response format: {data}"
    keyword_extraction_failed = "\nAn error occurred while calling the API.\nPlease verify the following:\n1. Your HUGGINGFACE_API_KEY is correct.\n2. The model name and suffix (e.g., ':together') are valid for the HF Router.\nError details: {e}"
    mcq_generation_failed = "Multiple-choice question generation failed: {e}"
    json_parsing_failed = "Failed to parse the model's JSON output for questions. Error: {e}\nRaw Output: {raw_output}"