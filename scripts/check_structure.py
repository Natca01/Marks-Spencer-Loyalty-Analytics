import os


def list_project_structure():
    # Finds the project root (Marks_Spencer) even if script is in /scripts
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)

    print(f"--- Full Project Structure for: {os.path.basename(project_root)} ---")

    for root, dirs, files in os.walk(project_root):
        # Ignore virtual env and git metadata
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'venv']

        level = root.replace(project_root, '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f"{subindent}{f}")


if __name__ == "__main__":
    list_project_structure()