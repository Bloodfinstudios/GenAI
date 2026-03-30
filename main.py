import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompt import system_prompt
import argparse
from call_function import available_functions
from call_function import call_function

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
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            ),
        )

        if response.usage_metadata is None:
            raise RuntimeError("API failure")

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if args.verbose:
            print("User prompt:", args.user_prompt)
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        function_results = []

        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)

                if not function_call_result.parts:
                    raise Exception("...")
                if not function_call_result.parts[0].function_response:
                    raise Exception("...")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("...")

                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return

    print("Maximum iterations reached.")

if __name__ == "__main__":
    main()
