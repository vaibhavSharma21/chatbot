
"""
file_handler.py

This module handles uploaded files.
"""

from pathlib import Path
import shutil


class FileHandler:
    """
    Handles saving and managing uploaded files.
    """


    def __init__(self):
        """
        Initialize upload directory.
        """

        # Get the directory where this file is located
        base_dir = Path(__file__).resolve().parent

        # Create absolute uploads path
        self.upload_folder = base_dir / "uploads"

        # Create uploads folder if it doesn't exist
        self.upload_folder.mkdir(parents=True, exist_ok=True)



    def save_file(self, uploaded_file):
        """
        Save an uploaded file.

        Returns
        -------
        str
            Path of the saved file.
        """
        
        file_path = self.upload_folder / uploaded_file.name

        print("=" * 50)
        print("Upload folder :", self.upload_folder)
        print("File path     :", file_path)
        print("Folder exists :", self.upload_folder.exists())
        print("Is directory  :", self.upload_folder.is_dir())
        print("=" * 50)

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        return str(file_path)


    def get_extension(self, file_path):
        """
        Return file extension.
        """

        return Path(file_path).suffix.lower()

    def is_image(self, file_path):

        return self.get_extension(file_path) in [
            ".png",
            ".jpg",
            ".jpeg"
        ]

    def is_pdf(self, file_path):

        return self.get_extension(file_path) == ".pdf"

    def is_docx(self, file_path):

        return self.get_extension(file_path) == ".docx"

    def is_text(self, file_path):

        return self.get_extension(file_path) == ".txt"
    