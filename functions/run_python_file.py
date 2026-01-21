import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file using the Python3 interpreter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Optional list of arguments passed to the python file program"
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        # Verify the working directory is valid
        full_working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(full_working_dir, file_path))
        valid_target = os.path.commonpath([full_working_dir, target_path]) == full_working_dir
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        # Run the python file
        command = ["python", target_path]
        if args is not None:
            command.extend(args)
        result = subprocess.run(command, cwd=full_working_dir, capture_output=True, text=True, timeout=30)
        response = ""
        if result.returncode != 0:
            response += f"Process exited with code {result.returncode}\n"
        if result.stdout == "" and result.stderr == "":
            response += f"No output produced\n"
        else:
            response += f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}\n"
        return response

    except Exception as e:
        return f"Error: executing Python file: {e}"