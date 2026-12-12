from pathlib import Path

# The "room": a workspace folder next to tools.py
WORKSPACE = (Path(__file__).parent / "workspace").resolve()

def safe_path(user_path):
    """Return the real path if it's inside WORKSPACE, otherwise None."""
    full = (WORKSPACE / user_path).resolve()
    if full.is_relative_to(WORKSPACE):
        return full
    return None

#function to read files
def read_file(file_path):
    path = safe_path(file_path)
    if path is None:
        return "Error: path not allowed"
    try:
        return path.read_text()
    except FileNotFoundError:
        return f"Error: file not found: {file_path}"
    except IsADirectoryError:
        return f"Error: {file_path} is a folder, not a file"
    except UnicodeDecodeError:
        return f"Error: {file_path} is not a text file"


if __name__ == "__main__":
    print(safe_path("notes.txt"))
    print(safe_path("../.env"))
    print(safe_path("/etc/passwd"))
    print(read_file("notes.txt"))
    print(read_file("../.env"))
    print(read_file("does_not_exist.txt"))