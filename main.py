import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

def main():
    if api_key is None:
        raise RuntimeError("unable to find api key")

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    for _ in range(20):
        if not call_model(messages, client):
            break



def call_model(messages, client):
    response = client.chat.completions.create(
        model="openrouter/free",
        tools=available_functions,
        messages=messages,
        temperature=0,
    )
    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")

    print("Response:")
    print(response.choices[0].message.content)

    message = response.choices[0].message
    messages.append(message)

    if not message.tool_calls:
        return False

    for tool_call in message.tool_calls:
        # function_args = json.loads(tool_call.function.arguments or "{}")
        # print(f"Calling function: {tool_call.function.name}({function_args})")
        result_message = call_function(tool_call, args.verbose)
        messages.append(result_message)
        if result_message["content"]:
            if args.verbose:
                print(f"-> {result_message['content']}")
        else:
            raise Exception("Error: no content returned")

    return True



if __name__ == "__main__":
    main()
