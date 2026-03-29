import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompt import system_prompt
import argparse 
from call_function import available_functions

def main():
    print("Hello from genai!")
    
    # Load the .env file 
    load_dotenv()
    
    # Grab the key from the environment
    api_key = os.environ.get("GEMINI_API_KEY")
    
    # Check if it exists BEFORE using it
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not detected in .env file or environment")

    # Initialize the client using the variable defined above
    client = genai.Client(api_key=api_key)
        
    # This is to handle command line arguments
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Generate content 
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        ),
    ) 

    # Check to make sure the API is responding
    if response.usage_metadata is None:
        raise RuntimeError("API failure") 

    # Prints data to the screen
    if args.verbose:
        print("User prompt:", args.user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
        print(response.text)

    if response.function_calls:
        for function_calls in response.function_calls:
            print(f"Calling function: {function_calls.name}({function_calls.args})")
    else:
        print(response.text)

if __name__ == "__main__":
    main()
