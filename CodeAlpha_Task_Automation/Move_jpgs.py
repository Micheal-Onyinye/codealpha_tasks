import os
import shutil

def move_jpgs(source_dir, dest_dir):
    """
    Moves all .jpg files from a source directory to a destination directory.
    """
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print(f"Created directory: {dest_dir}")

    files_moved = 0
    for filename in os.listdir(source_dir):
        if filename.lower().endswith(".jpg"):
            source_path = os.path.join(source_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            try:
                shutil.move(source_path, dest_path)
                print(f"Moved: {filename} to {dest_dir}")
                files_moved += 1
            except FileNotFoundError:
                print(f"Warning: {filename} not found in {source_dir}, skipping.")
            except Exception as e:
                print(f"Error moving {filename}: {e}")
    
    if files_moved == 0:
        print(f"No .jpg files found to move from {source_dir}")

if __name__ == "__main__":
    print("--- Running script: move_jpgs.py ---")
    
    source_folder = "source_images"
    destination_folder = "destination_images"

    # Clean up previous runs
    if os.path.exists(source_folder):
        shutil.rmtree(source_folder)
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)

    os.makedirs(source_folder)
    print(f"Created directory: {source_folder}")

    # Create some dummy jpg files for demonstration
    for i in range(3):
        with open(os.path.join(source_folder, f"image_{i+1}.jpg"), "w") as f:
            f.write(f"dummy jpg content {i+1}")
    with open(os.path.join(source_folder, "document.txt"), "w") as f:
        f.write("This is a text document, not a JPG.")
    
    print(f"Created dummy files in {source_folder} for demonstration.")
    
    move_jpgs(source_folder, destination_folder)
    print("\nScript finished.")
