import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import MAX_ITERATIONS

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

from functions.call_function import call_function


raw_args = sys.argv[1:]
verbose = False
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

If uncertain look at the files/directories in the current directory and evaluate the request.
Never change overall functionality when modifying files.
Always verify that bugs exist before attempting a fix and always ensure that the
bug is resolved.
Keep the inputs and outputs the same while updating files.

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)


prompt = ""

if not raw_args:
    print('Usage: python main.py "your prompt" < --verbose >')
    sys.exit(1)

verbose = "--verbose" in raw_args
args = []

for arg in raw_args:
    if not "--" in arg:
        args.append(arg)

prompt = " ".join(args)

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]

client = genai.Client(api_key=api_key)

for i in range(MAX_ITERATIONS):
    try:
        response = client.models.generate_content(model='gemini-2.0-flash-001',
                                                  contents=messages,
                                                  config=types.GenerateContentConfig(
                                                      tools=[available_functions], system_instruction=system_prompt
                                                  ))

        for candidate in response.candidates:
            messages.append(
                types.Content(role="model",
                              parts=candidate.content.parts),
            )

        if verbose:
            print(f"User prompt: {prompt}")


        if not response.function_calls and response.text:
            print("Final response:")
            print(response.text)
            if verbose:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            break

        for function_call_part in response.function_calls:
            result = call_function(function_call_part, verbose)

            if not result.parts or not result.parts[0].function_response:
                raise Exception("Function call ran into a problem")

            if verbose:
                print(f"-> {result.parts[0].function_response.response}")

            messages.append(
                types.Content(role="user", parts=result.parts)
            )

    except Exception as e:
        print(f"Error: Something went wrong {e}")


