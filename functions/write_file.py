import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to the provided file, create if does not exist",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath to write the content to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to place in the specified filepath.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(path)

    if not abs_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    parent_dir = os.path.dirname(abs_path)

    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except:
            return f'Error: Could not create parent directories'

    with open(abs_path, 'w') as file:
        try:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception:
            return f'Error: Could not write to file "{file_path}"'

