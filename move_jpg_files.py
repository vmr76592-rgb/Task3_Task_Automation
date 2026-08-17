import os
import shutil

def move_jpg_files(source_folder: str, destination_folder: str):
    """
    Moves all .jpg files from source_folder to destination_folder.
    Uses 'os' for file and path handling, and 'shutil' for moving files.
    """
    # Ensure source directory exists
    if not os.path.exists(source_folder):
        print(f"Error: Source directory '{source_folder}' does not exist.")
        return

    # Create destination directory if it doesn't exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"Created destination directory: '{destination_folder}'")

    moved_count = 0
    # Iterate through all files in the source folder
    for filename in os.listdir(source_folder):
        if filename.lower().endswith('.jpg') or filename.lower().endswith('.jpeg'):
            source_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)
            
            # Move file
            shutil.move(source_path, dest_path)
            print(f"Moved: {filename} -> {destination_folder}")
            moved_count += 1

    print(f"\nTask Complete: Moved {moved_count} image file(s) to '{destination_folder}'.")

if __name__ == "__main__":
    # Example usage
    src = os.path.join(os.path.dirname(__file__), "sample_data", "unorganized_files")
    dest = os.path.join(os.path.dirname(__file__), "sample_data", "jpg_images")

    print("--- Option 1: Move .jpg Files ---")
    move_jpg_files(src, dest)
