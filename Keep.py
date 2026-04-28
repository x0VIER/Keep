import os
import sys
import logging
import json
import shutil
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("save.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

class Save:
    """
    The 'Save' tool for universal context preservation and state archiving.
    Allows for quick snapshots of files, folders, or entire environment states.
    """
    def __init__(self, archive_root="archives"):
        self.archive_root = Path(archive_root)
        self.archive_root.mkdir(exist_ok=True)

    def quick_save(self, target_path, label="general"):
        """
        Creates a timestamped copy of a file or directory for safekeeping.
        """
        target = Path(target_path)
        if not target.exists():
            logging.error(f"Target not found: {target_path}")
            return False

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_folder = self.archive_root / f"{label}_{timestamp}"
        save_folder.mkdir(parents=True, exist_ok=True)

        try:
            if target.is_file():
                shutil.copy2(target, save_folder / target.name)
            else:
                shutil.copytree(target, save_folder / target.name, dirs_exist_ok=True)
            
            logging.info(f"Context saved successfully to: {save_folder}")
            print(f"Success: '{target.name}' saved to archives.")
            return True
        except Exception as e:
            logging.error(f"Save failed: {e}")
            return False

    def run(self):
        print("Save: Universal Context Saver active.")
        # Self-save as a demo
        self.quick_save("Save.py", label="self_audit")

def main():
    saver = Save()
    # Check if directory argument was provided
    if len(sys.argv) > 1:
        saver.quick_save(sys.argv[1])
    else:
        saver.run()

if __name__ == "__main__":
    main()
