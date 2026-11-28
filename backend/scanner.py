import os


def scan_files():
    files = []
    for root, directories, filenames in os.walk("/home/shahir/mnt"):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            files.append(file_path)
            
    return files
