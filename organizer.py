import os
from dotenv import load_dotenv
import time
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Load variables from .env file
load_dotenv()

# --- CONFIGURATION ---
# Pulling from the .env file instead of hardcoding
folder_to_track = os.getenv('TRACK_FOLDER')
destination_base = os.getenv('DESTINATION_BASE')

# Map extensions to folder names
EXTENSION_MAP = {
    '.pdf' : 'Documents',
    '.docx' : 'Documents',
    '.txt' : 'Documents',
    '.jpg' : 'Images',
    '.jpeg' : 'Images',
    '.png' : 'Images',
    '.zip' : 'Archives',
    '.mp4' : 'Videos',
    '.csv' : 'Data'
}

class MoveHandler(FileSystemEventHandler):
    def on_modified(self,event):
        for filename in os.listdir(folder_to_track):
            # Get file extension
            extension = os.path.splitext(filename)[1].lower()

            if extension in EXTENSION_MAP:
                dest_folder = os.path.join(destination_base , EXTENSION_MAP[extension])

                # Create folder if it doesn't exist
                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)

                src = os.path.join(folder_to_track , filename)
                new_destination = os.path.join(dest_folder , filename)

                # Move the file
                try:
                    shutil.move(src , new_destination)
                    print(f"Moved: {filename} to {EXTENSION_MAP[extension]}")
                except Exception as e:
                    print(f"Error moving {filename} : {e}")

# --- EXECUTION ---
event_handler = MoveHandler()
observer = Observer()
observer.schedule(event_handler , folder_to_track , recursive =False)
observer.start()

try:
    print(f"Monitoring {folder_to_track}...")
    while True:
        time.sleep(10)
except KeyboardInterrupt:
    observer.stop()
observer.join()

