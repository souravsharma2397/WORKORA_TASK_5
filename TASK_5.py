
import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename="organiser.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def organise_folder(folder_path):

    if not os.path.isdir(folder_path):
        print("Invalid folder path!")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov"],
        "Audio": [".mp3", ".wav", ".aac"],
        "Archives": [".zip", ".rar", ".7z"],
        "Python": [".py"],
    }

    for filename in os.listdir(folder_path):

        source = os.path.join(folder_path, filename)

        if os.path.isfile(source):

            extension = os.path.splitext(filename)[1].lower()

            category = "Others"

            for folder, extensions in file_types.items():
                if extension in extensions:
                    category = folder
                    break

            destination_folder = os.path.join(
                folder_path, category
            )

            os.makedirs(destination_folder, exist_ok=True)

            destination = os.path.join(
                destination_folder, filename
            )

            # Avoid overwriting existing files
            if os.path.exists(destination):
                name, ext = os.path.splitext(filename)
                counter = 1

                while os.path.exists(destination):
                    new_name = f"{name}_{counter}{ext}"
                    destination = os.path.join(
                        destination_folder, new_name
                    )
                    counter += 1

            shutil.move(source, destination)

            logging.info(
                f"Moved: {filename} -> {category}"
            )

            print(f"Organised: {filename} -> {category}")

    print("\nFolder organisation completed!")
    print("Check organiser.log for move history.")


# Main program
if __name__ == "__main__":

    print("=" * 40)
    print("       FILE ORGANISER AUTOMATION")
    print("=" * 40)

    folder = input("Enter folder path: ").strip().strip('"')

    organise_folder(folder)
