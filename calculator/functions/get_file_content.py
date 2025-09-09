import os
from calculator.functions.config import MAX_CHARS

def get_file_content(working_directory, file_path):
    
    abs_working_directory = os.path.abspath(working_directory)
    current_path = os.path.abspath(
        os.path.join(abs_working_directory, file_path))

    if not current_path.startswith(abs_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if os.path.isfile(current_path):
        with open(current_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        if len(file_content_string) == MAX_CHARS:
            file_content_string = f"{file_content_string} [...File \"{file_path}\" truncated at {MAX_CHARS}]"
        return file_content_string
        
    else:
        return f'Error: File not found or is not a regular file: "{file_path}"'