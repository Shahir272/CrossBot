
import os

def scan_files(source_dir):

    files = []

    for root, directories, filenames in os.walk(source_dir):

        for filename in filenames:

            file_path = os.path.join(root, filename)

            relative_path = os.path.relpath(
                file_path, source_dir
            )

            files.append({
                "full_path": file_path,
                "relative_path": relative_path
            })

    return files
