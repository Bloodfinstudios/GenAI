import os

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

