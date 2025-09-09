import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    
    abs_working_directory = os.path.abspath(working_directory)
    current_path = os.path.abspath(
        os.path.join(abs_working_directory, file_path))

    if not current_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(current_path):
        return f'Error: File "{file_path}" not found.'
    if not current_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        script = subprocess.run(
            ["python", current_path] + (args or []), 
            timeout=30, 
            capture_output=True, 
            text=True, 
            cwd=abs_working_directory)
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    output = []

    if script.stdout:
        output.append(f'STDOUT:\n{script.stdout}')
    if script.stderr:
        output.append(f'STDERR:\n{script.stderr}')
    if script.returncode != 0:
        output.append(f"Process exited with code {script.returncode}")

    if output:
        return '\n'.join(output)
    else:
        return 'No output produced.'
