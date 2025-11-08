import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    path = os.path.join(working_directory, directory)
    abs_path = os.path.abspath(path)

    if not abs_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(abs_path):
        return f'Error: "{directory}" is not a directory'

    files = os.listdir(abs_path)
    file_strings = []
    
    for file in files:
        file_path = os.path.join(abs_path, file)
        size = os.path.getsize(file_path)
        is_dir = os.path.isdir(file_path)
        file_string = f'{file}: file_size={size} bytes, is_dir={is_dir}'
        file_strings.append(file_string)

    return "\n".join(file_strings)

if __name__ == "__main__":
    res = get_files_info("calculator", ".")
    print(res)

