import os
import zipfile
import shutil
from pathlib import Path


def create_project_zip():
    # Create a temporary directory to assemble the project
    temp_dir = Path("temp_resume_builder")
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    temp_dir.mkdir()

    # Copy project files
    files_to_copy = [
        "manage.py",
        "requirements.txt",
        "setup.py",
        "create_zip.py",
    ]

    directories_to_copy = [
        "resume_builder",
        "builder",
        "templates",
        "static",
    ]

    for file in files_to_copy:
        if Path(file).exists():
            shutil.copy2(file, temp_dir / file)

    for directory in directories_to_copy:
        if Path(directory).exists():
            shutil.copytree(directory, temp_dir / directory)

    # Create the zip file
    zip_path = "resume_builder_project.zip"
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                if file.endswith(('.pyc', '.pyo', '.db', '.log')):
                    continue
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, temp_dir)
                zipf.write(file_path, arcname)

    # Clean up
    shutil.rmtree(temp_dir)

    print(f"Project zipped to {zip_path}")
    print(f"File size: {os.path.getsize(zip_path) / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    create_project_zip()