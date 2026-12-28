import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=30
        )

        command_result = ""
        if result.returncode > 0:
            command_result += f'Process exited with code {result.returncode}\n'

        if not result.stdout and not result.stderr:
            command_result += f'No output produced\n'

        if result.stdout:
            command_result += f'STDOUT: {result.stdout}\n'

        if result.stderr:
            command_result += f'STDERR: {result.stderr}\n'

        return command_result
        
    except Exception as e:
        info_str += f'Error: {e}\n'
        return info_str