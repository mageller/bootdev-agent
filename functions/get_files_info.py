import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    info_str = ""
    if directory == ".":
        info_str += "Result for current directory:\n"
    else:
        info_str += f"Result for '{directory}' directory:\n"
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            info_str += f'  - Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
            return info_str

        if not os.path.isdir(target_dir):
            info_str += f'  - Error: "{directory}" is not a directory\n'
            return info_str

        file_contents = os.listdir(target_dir)
        for file in file_contents:
            new_path = os.path.join(target_dir,file)
            info_str += f"  - {file}: file_size={os.path.getsize(new_path)} is_dir={os.path.isdir(new_path)}\n"

        return info_str
    except Exception as e:
        info_str += f'Error: {e}\n'
        return info_str

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}