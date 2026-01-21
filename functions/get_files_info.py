import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        # Verify the working directory is valid
        full_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(full_working_dir, directory))
        valid_target = os.path.commonpath([full_working_dir, target_dir]) == full_working_dir
        if not valid_target:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # Get the directories contents
        dir_contents = os.listdir(target_dir)
        files_info = ""
        for item in dir_contents:
            file_path = os.path.join(target_dir, item)
            files_info += f"- {item}: file_size={os.path.getsize(file_path)}, is_dir={os.path.isdir(file_path)}\n"
        return files_info
    except Exception as e:
        return f"Error: Exception occurred attempting to get files info: {e}"