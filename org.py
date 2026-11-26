
import os
import shutil

folder_path = "C:\\Users\\MOHAMED AUWAIS\\OneDrive\\Desktop\\test folder"

list_files = os.listdir(folder_path)

print(f"Files in the folder: {list_files}")

user_input = input(
    "Enter the file extension you want to move (e.g., .txt, .jpg, .pdf): "
)

for file in list_files:
    ext = os.path.splitext(file)[1]

    if ext == user_input:
        if ext == ".txt":
            folder_name = "Text Files"
            destination = os.path.join(folder_path, folder_name)

            os.makedirs(destination, exist_ok=True)

            source = os.path.join(folder_path, file)
            shutil.move(source, destination)

            print(f"Moved the {file} to {destination}")

        elif ext == ".jpg":
            folder_name = "Image Files"
            destination = os.path.join(folder_path, folder_name)

            os.makedirs(destination, exist_ok=True)

            source = os.path.join(folder_path, file)
            shutil.move(source, destination)

            print(f"Moved the {file} to {destination}")

        elif ext == ".pdf":
            folder_name = "PDF Files"
            destination = os.path.join(folder_path, folder_name)

            os.makedirs(destination, exist_ok=True)

            source = os.path.join(folder_path, file)
            shutil.move(source, destination)

            print(f"Moved the {file} to {destination}")

    else:
        print(f"File {file} does not match the specified extension.")

print("File organization completed!")


