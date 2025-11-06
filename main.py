from openai import OpenAI
from User_output import *
from AI_functions import *

# Get API key from environment variable
# script_dir = os.path.dirname(os.path.abspath(__file__))
# dotenv_path = os.path.join(script_dir, '.env')

# # Step 2: Try loading the .env file
# load_success = load_dotenv(dotenv_path)
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
# if not HUGGINGFACE_API_KEY:
#     print("❌ Please set your API keys in the environment variables OPENAI_API_KEY and HUGGINGFACE_API_KEY.")
#     exit()


# SUMMARY_MODEL = "facebook/bart-large-cnn"  # summarization model
# HF_MODEL_NAME = "openai/gpt-oss-20b:together" 
# API_URL = f"https://router.huggingface.co/hf-inference/models/{SUMMARY_MODEL}"

# HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

# if not HUGGINGFACE_API_KEY:
#     print(ErrorOutputs.enviorment_variable_incorrect.format(var="HUGGINGFACE_API_KEY"))
#     exit(1)


def main():
    print(UserPrompts.welcome)

    text = UserPrompts.get_file_text()
    print(UserPrompts.summary_start)
    summary = summarize_text(text)
    print(UserPrompts.summary_output.format(summary=summary))

    client = OpenAI(
        api_key=HUGGINGFACE_API_KEY,
        base_url="https://router.huggingface.co/v1" 
    )

    print(UserPrompts.key_word_input)
    num_keywords = UserPrompts.get_input_number(range_min=5, range_max=10)
    get_keywords(text, num_keywords, client)

    # --- MCQ Question Generation (New Section) ---
    print(UserPrompts.mcq_input)
    num_questions = UserPrompts.get_input_number(range_min=0, range_max=5) # Re-using get_input_number for question count
    generate_mcq_questions(text, num_questions, client)


if __name__ == "__main__":
    main()
