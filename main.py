import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    # Get Gemini API key from environment
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Cannot find Gemini API Key")
    
    # Initialize the Gemini client
    client = genai.Client(api_key=api_key)

    # Get user request
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Store the user prompts as messages
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    success = False
    # Limit the calls to the agent
    for _ in range(20):
        # Use the messages to talk to the client
        content = client.models.generate_content(model="gemini-2.5-flash", contents=messages,
                                                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))
        if content.usage_metadata is None:
            raise RuntimeError("No client response metadata")
        
        # Track message history
        for msg in content.candidates:
            messages.append(msg.content)
        
        # Handle message response
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {content.usage_metadata.candidates_token_count}")
        function_responses = []
        if content.function_calls is not None:
            for function_call in content.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if len(function_call_result.parts) == 0:
                    raise Exception("Function call result parts should not be empty")
                function_response = function_call_result.parts[0].function_response
                if function_response is None or function_response.response is None:
                    raise Exception("Function response is missing")
                function_responses.append(function_call_result.parts[0])
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            

            # Add the function response to the messages history
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            # No more actions from the agent, end the loop
            print(content.text)
            success = True
            break

    if not success:
        print("The agent was unable to complete the requested action in a reasonable amount of time")
        sys.exit(1)

if __name__ == "__main__":
    main()
