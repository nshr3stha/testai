import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import MAX_ITERS
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def main():
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args= parser.parse_args()
    

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Missing Gemeni API Key")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")
    
    for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)
    

def generate_content(client, messages, verbose):
    #response = #user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    #model='gemini-2.5-flash', 
    #model='gemini-2.0-flash', 
    #model='gemini-3-flash-preview', 
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
    )

    if not response.usage_metadata:
        raise RuntimeError("Cannot get Usage Metadata from the API reqests")
    
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    #adding history to the message
    if response.candidates:
        #messages.append(response.candidates[0].content)
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not response.function_calls:
        return response.text
    
    function_responses = []
    for function_call in response.function_calls:
        #func_output.append(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call, verbose=verbose)

        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
            or not function_call_result.parts[0].function_response.response
        ):
            raise RuntimeError(f"Empty function response for {function_call.name}")

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])
    
    messages.append(types.Content(role="user", parts=function_responses))


if __name__ == "__main__":
    main()
