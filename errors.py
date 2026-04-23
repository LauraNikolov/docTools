import os


def validate_input(path: str):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    if os.path.isdir(path):
        raise IsADirectoryError(f"Is a directory: {path}")
    if not os.access(path, os.R_OK):
        raise PermissionError(f"Permission error: {path}")


def validate_output(output_dir: str, output_name: str):
    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        raise NotADirectoryError(f"Not a directory: {output_dir}")
    os.makedirs(output_dir, exist_ok=True)
    if not os.access(output_dir, os.W_OK):
        raise PermissionError(f"Permission error: {output_dir}")
    output_path = os.path.join(output_dir, output_name)
    if os.path.exists(output_path) and not os.access(output_path, os.W_OK):
        raise PermissionError(f"Permission error: {output_path}")


def validate_prompt(prompt: str):
    if "{text}" not in prompt:
        raise ValueError("Prompt must contain {text}")
    try:
        prompt.format(text="test")
    except KeyError as e:
        raise KeyError(f"Malformed variable: {e}")
