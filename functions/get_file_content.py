import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists the contents of a file within the working directory, up to a maximum character limit",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file relative to the working directory"
            )
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        # Verify the working directory is valid
        full_working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(full_working_dir, file_path))
        valid_target = os.path.commonpath([full_working_dir, target_path]) == full_working_dir
        if not valid_target:
            return f'Error: Cannot access "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Open the file and read its contents
        target_file = open(target_path)
        contents = target_file.read(MAX_CHARS)
        if target_file.read(1):
            contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return contents

    except Exception as e:
        return f"Error: Exception occurred attempting to get file content: {e}"