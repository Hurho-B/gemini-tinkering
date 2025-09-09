import os

def write_file(working_directory, file_path, content):
    
    abs_working_directory = os.path.abspath(working_directory)
    current_path = os.path.abspath(
        os.path.join(abs_working_directory, file_path))

    if not current_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    with open(current_path, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'