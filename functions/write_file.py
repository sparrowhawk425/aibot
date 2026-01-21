import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes contents of a file, creating the file if necessary, overwriting the existing contents otherwise",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="File contents to be written to the specified file"
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        # Verify the working directory is valid
        full_working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(full_working_dir, file_path))
        valid_target = os.path.commonpath([full_working_dir, target_path]) == full_working_dir
        if not valid_target:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # Write file content
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        with open(target_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: Exception occurred attempting to write the file content: {e}"