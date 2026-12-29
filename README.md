# 📁 File Organiser Automation

A simple Python automation project that organises messy folders by sorting files into separate directories based on their file extensions.

## ✨ Features

- Automatically organises files by type.
- Creates folders if they don't exist.
- Supports images, documents, videos, audio, archives and Python files.
- Places unknown file types in an Others folder.
- Prevents overwriting files with duplicate names.
- Maintains a log of every file movement.
- Simple command-line interface.

## 🛠️ Technologies Used

- Python 3
- OS Module
- Shutil Module
- Logging Module

## 📂 Folder Categories

| Category | File Types |
|---|---|
| Images | JPG, PNG, GIF, WEBP |
| Documents | PDF, DOCX, TXT, XLSX |
| Videos | MP4, MKV, AVI |
| Audio | MP3, WAV, AAC |
| Archives | ZIP, RAR, 7Z |
| Python | PY |
| Others | Remaining file types |

## 🚀 How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Run the following command:

```bash
python file_organiser.py
```

4. Enter the folder path you want to organise.

## 📋 Logging

All file movements are recorded in `organiser.log`, including the file name and destination category.

## ⚠️ Important Note

Always test the script on a sample folder before using it on important files because the program moves files from their original locations.

## 👨‍💻 Author

Sourav Sharma

## 📜 License

This project is open-source and available for educational purposes.