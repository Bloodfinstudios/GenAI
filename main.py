import os
from dotenv import load_dotenv
from google import genai

def main():
    print("Hello from genai!")
    
    # 1. Load the .env file first
    load_dotenv()
    
    # 2. Grab the key from the environment
    api_key = os.environ.get("GEMINI_API_KEY")
    
    # 3. Check if it exists BEFORE using it
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not detected in .env file or environment")

    # 4. Initialize the client using the variable defined above
    client = genai.Client(api_key=api_key)

    # 5. Generate content (Note: fixed 'responce' typo)
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents='Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.'
    )

    if response.usage_metadata == None:
        raise RuntimeError("API failure") 

    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
    print(response.text)

if __name__ == "__main__":
    main()
