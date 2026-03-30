import os
from google.genai import types

def write_file(working_directory, file_path, content):
   
    try:
        abs_dir = os.path.abspath(os.path.join(working_directory, file_path)) 
        work_dir = os.path.abspath(working_directory)


        if os.path.commonpath([abs_dir, work_dir]) != work_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(abs_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'


        os.makedirs(os.path.dirname(abs_dir), exist_ok=True)

        with open(abs_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)' 

    except Exception as e: 
        return f"Error: {e}"

# This allows the AI to write or overwrite a file
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Allows the Ai to write or overwrite to a file",
    parameters=types.Schema(
       type=types.Type.OBJECT,
       properties={
           "file_path": types.Schema( 
               type=types.Type.STRING,
               description="Checks the file_path",
           ),
               "content": types.Schema(
                   type=types.Type.STRING,
                   description="Allows the Ai to read the content file"
            ),
        },
       required=["file_path", "content"],
    ),
)

