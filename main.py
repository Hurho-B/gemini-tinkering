import os
import sys
from system_info import config
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-tinker-test!")

    user_input = sys.argv
    verbose = False

    print(user_input)

    try:
        user_prompt = user_input[1]
    except:
        raise Exception("No prompt was provided")
        return 1
    
    try: 
        if user_input[2] == "--verbose":
            verbose = True
    except:
        verbose = False

    conv_history = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),]
    

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=conv_history, 
        config=config)
    
    if verbose:
        print(f"User prompt: {user_prompt}")

    if response.function_calls:
        call_function(response.function_calls, verbose)
    else:
        print(response.text)

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

def call_function(function_call_part, verbose=False):
    
    if verbose:
        print(f"Calling function: {function_call_part[0].name}({function_call_part[0].args})")
    else:
        print(f" - Calling function: {function_call_part[0].name}")

        return f"{function_call_part[0].name}(./calculator, {function_call_part[0].arg})"

if __name__ == "__main__":
    main()
