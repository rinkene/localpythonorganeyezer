from pathlib import Path
import shutil

#pathway for Downloads
downloads = Path.home() / "Downloads"

#Creates 4 folders for: Images, Archieves, Installers, Documents
installers = downloads / "Installers"
images = downloads / "Images"
documents = downloads / "Documents"
archives = downloads / "Archives"

installers.mkdir(exist_ok=True)
images.mkdir(exist_ok=True)
documents.mkdir(exist_ok=True)
archives.mkdir(exist_ok=True)

for file in downloads.iterdir():
    if file.suffix == ".exe":
        shutil.move(file, installers / file.name)
    elif file.suffix == ".jpg" or file.suffix == ".png":
        shutil.move(file, images / file.name)
    elif file.suffix in [".zip", ".exe", ".7z"]:
        shutil.move(file, archives / file.name)
    elif file.suffix == ".pdf":
        shutil.move(file, documents / file.name)