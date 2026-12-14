# # Python file-handling operations

# from pathlib import Path

# # Create and open files
#file = open("C:\Users\Admin\Documents\training\example.txt", "r")       # Open for writing (creates/truncates)
#file.close()

# file = open("example.txt", "a")       # Open for appending
# file.close()

# file = open("example.txt", "r")       # Open for reading
# file.close()

# file = open("example.txt", "x")       # Create, but fail if the file exists
# file.close()

# # Safe recommended syntax
# with open("example1.txt", "w", encoding="utf-8") as file:
#     file.write("Hello, world!\n")       # Write text
#     file.writelines(["Line 1\n", "Line 2\n"])

# with open("example.txt", "r", encoding="utf-8") as file:
#     text = file.read()                   # Read all text
#     print(text)

# with open("example1.txt", "w", encoding="utf-8") as file:
#     file.write(text)


# with open("example1.txt", "r", encoding="utf-8") as file:
#     print(file.read(5))                  # Read at most 5 characters
#     print(file.readline())               # Read one line
#     print(file.readlines())              # Read all lines as a list

file1=open("example1.txt", "r", encoding="utf-8")
for line in file1:
    if "text" in line:
        print(line.strip())
file1.close()

# with open("example.txt", "r", encoding="utf-8") as file:
#     for line in file:                    # Iterate over lines
#         print(line, end="")

# # Position and flushing
# with open("example.txt", "r+", encoding="utf-8") as file:
#     print("Position:", file.tell())      # Current position
#     file.seek(0)                         # Move to a position
#     print(file.read(5))
#     file.flush()                         # Flush buffered writes

# # Append and binary modes
# with open("example.txt", "a", encoding="utf-8") as file:
#     file.write("Appended text\n")

# with open("data.bin", "wb") as file:
#     file.write(b"Binary data")

# with open("data.bin", "rb") as file:
#     data = file.read()

# # Path operations
# path = Path("example.txt")
# print(path.exists())                     # Check existence
# print(path.is_file())                    # Is it a file?
# print(path.is_dir())                     # Is it a directory?
# print(path.name)                         # File name
# print(path.suffix)                       # File extension
# print(path.parent)                       # Parent directory
# print(path.absolute())                   # Absolute path

# path.write_text("Created with pathlib", encoding="utf-8")
# print(path.read_text(encoding="utf-8"))

# folder = Path("test_folder")
# folder.mkdir(exist_ok=True)              # Create directory
# folder.mkdir(exist_ok=True)
# (folder / "inside.txt").write_text("Inside", encoding="utf-8")
# print(list(folder.iterdir()))            # List directory contents
# print(list(Path(".").glob("*.txt")))    # Find matching files

# # Rename and delete
# Path("inside.txt").touch()
# Path("inside.txt").rename("renamed.txt")
# Path("renamed.txt").unlink()            # Delete file
# (folder / "inside.txt").unlink()
# folder.rmdir()                           # Delete empty directory

# # Delete example files
# Path("example.txt").unlink(missing_ok=True)
# Path("data.bin").unlink(missing_ok=True)

# # Recursive and temporary operations
# import shutil
# import tempfile

# shutil.copy("source.txt", "copy.txt") if Path("source.txt").exists() else None
# shutil.move("copy.txt", "moved.txt") if Path("copy.txt").exists() else None

# with tempfile.TemporaryDirectory() as temp_folder:
#     temp_file = Path(temp_folder) / "temp.txt"
#     temp_file.write_text("Temporary", encoding="utf-8")
