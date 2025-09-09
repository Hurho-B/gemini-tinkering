import os
from system_info import schema_get_files_info

def get_files_info(working_directory, directory="."):

    abs_working_directory = os.path.abspath(working_directory)
    current_path = os.path.abspath(
        os.path.join(abs_working_directory, directory))

    if not current_path.startswith(abs_working_directory):
        return print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

    if os.path.isdir(current_path):
        for child in list(os.listdir(current_path)):
            file = os.path.abspath(
                os.path.join(current_path, child))
            print(f"- {file}: file_size={os.path.getsize(file)}, is_dir={os.path.isdir(file)}")
    else:
        return print(f'Error: "{directory}" is not a directory')