"""Service for file management."""

import os
from datetime import datetime
from pathlib import Path

from werkzeug.utils import secure_filename


class FileService:
    """Handles file operations for generated Excel files."""

    def __init__(self, upload_folder: str = "generated_files"):
        """
        Initialize file service.

        Args:
            upload_folder: Folder to store files
        """
        self.upload_folder = upload_folder
        self._ensure_folder_exists()

    def _ensure_folder_exists(self) -> None:
        """Create upload folder if it doesn't exist."""
        Path(self.upload_folder).mkdir(parents=True, exist_ok=True)

    def get_file_path(self, filename: str) -> str:
        """
        Get full file path.

        Args:
            filename: Name of the file

        Returns:
            Full file path
        """
        secure_name = secure_filename(filename)
        return os.path.join(self.upload_folder, secure_name)

    def file_exists(self, filename: str) -> bool:
        """
        Check if file exists.

        Args:
            filename: Name of the file

        Returns:
            True if file exists, False otherwise
        """
        filepath = self.get_file_path(filename)
        return os.path.exists(filepath)

    def cleanup_old_files(self, max_age_hours: int = 24) -> int:
        """
        Remove files older than specified hours.

        Args:
            max_age_hours: Maximum age in hours

        Returns:
            Number of files deleted
        """
        deleted_count = 0

        try:
            current_time = datetime.now().timestamp()

            for filename in os.listdir(self.upload_folder):
                filepath = os.path.join(self.upload_folder, filename)

                if os.path.isfile(filepath):
                    file_age = current_time - os.path.getmtime(filepath)

                    if file_age > max_age_hours * 3600:
                        os.remove(filepath)
                        deleted_count += 1

        except Exception as e:
            print(f"Error cleaning up files: {str(e)}")

        return deleted_count
