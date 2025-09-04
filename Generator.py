import os
import re

def generate_project_from_spec(input_file: str, output_base_dir: str = "."):
    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Find the root folder
    project_root = None
    for i, line in enumerate(lines):
        if re.search(r"\bProject Structure\b", line):  # ✅ Supports any prefix
            for j in range(i + 1, len(lines)):
                if lines[j].strip() and not lines[j].strip().startswith("├") and not lines[j].strip().startswith("└"):
                    project_root = lines[j].strip().rstrip("/")
                    break
            break
            
    if not project_root:
        raise ValueError("Project root not found")

    project_dir = os.path.join(output_base_dir, project_root)
    os.makedirs(project_dir, exist_ok=True)
    print(f"📁 Creating project folder: {project_dir}")

    # File start pattern
    file_header_pattern = re.compile(r"^(?:🔐|📦|🔁|🧼|🚀|📄|🔧)?\s*(.+?\.(?:py|txt|env))\s*$")

    current_file = None
    buffer = []
    files_data = {}

    for line in lines:
        match = file_header_pattern.match(line.strip())
        if match:
            # Save previous file if exists
            if current_file and buffer:
                files_data[current_file] = ''.join(buffer).rstrip() + "\n"
                buffer = []

            current_file = match.group(1).strip()
        elif current_file:
            buffer.append(line)

    # Save last file
    if current_file and buffer:
        files_data[current_file] = ''.join(buffer).rstrip() + "\n"

    # Write files
    for filename, content in files_data.items():
        file_path = os.path.join(project_dir, filename)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"✅ Created file: {file_path}")

    print("\n🎉 Project generation complete!")

# Example usage:
generate_project_from_spec("project_input.txt", "./")
