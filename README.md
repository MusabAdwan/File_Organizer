🗂️ Desktop File Organizer
📌 Project Description

This Python script automatically organizes files on your Desktop into categorized folders based on their file extensions.
It helps keep your workspace clean by moving files like images, documents, videos, and more into their respective folders.

⚙️ Features

Organizes files by type (images, documents, videos, audio, archives, executables).

Automatically creates category folders if they don’t exist.

Skips unknown file types without deleting them.

Works on any system with Python installed.

📂 File Categories

images → .jpg, .jpeg, .png, .gif, .bmp

documents → .pdf, .doc, .docx, .txt, .odt

videos → .mp4, .mov, .avi, .mkv

audio → .mp3, .wav, .flac

archives → .zip, .rar, .7z

executables → .exe, .msi

🚀 How to Run

Make sure you have Python 3.x installed.

Download or clone this repository:

git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>


Run the script:

python desktop_file_organizer.py


Your Desktop files will be sorted into their respective folders. ✅

📌 Example

Before running:

Desktop/
 ├── photo.jpg
 ├── resume.docx
 ├── song.mp3
 └── video.mp4



After running:

Desktop/
 ├── images/photo.jpg
 ├── documents/resume.docx
 ├── audio/song.mp3
 └── videos/video.mp4

