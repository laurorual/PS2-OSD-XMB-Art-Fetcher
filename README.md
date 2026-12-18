# PS2 OSD-XMB Art Fetcher
<p align="center"><img width="802" height="632" alt="Captura de tela 2025-09-17 165813" src="https://github.com/user-attachments/assets/b8be29f0-ed7c-404f-ab62-76c8f57a9b00" /></p>


A tool that automatically fetches and formats high-quality artwork (icons and backgrounds) for PS1 and PS2 games to use with the OSD-XMB PlayStation 2 homebrew.

# ✨ Features
Automated Artwork Fetching: Downloads ICON0.PNG (icons) and PIC1.PNG (backgrounds) for PS2 ISO games and PS1 POPStarter VCD images

Smart Game Identification: Extracts PS2 GameIDs from ISO files using the PCSX2 database, and PS1 serials from POPStarter VCD images using the DuckStation game database

Automatic Artwork Resizing: Converts ICON0.PNG to 128x128 and PIC1.PNG to 640x448, preserving aspect ratio and reducing file size

Launchbox Games Database and SteamGridDB Integration: Pulls high-quality artwork from the largest game art databases

Multi-Platform: Works on Windows, Linux and macOS systems

Caching System: Avoids redundant API calls for faster subsequent runs

Multi-Language Support: English and Portuguese interfaces

# 🚀 Usage
For Most Users (Recommended) - Using Pre-built Binaries:

1. Open the [Releases](https://github.com/laurorual/PS2-OSD-XMB-Art-Fetcher/releases) page.
2. On Windows, download and run `PS2_OSD-XMB_Art_Fetcher.exe`.
3. On Linux or macOS, build the GUI executable from source using the instructions below.
4. (Optional) Create a SteamGridDB account and add an API key. The key is optional; LaunchBox artwork and the PS1 game database can be used without it.

# 📁 Expected Directory Structure

    your_storage_root/
    ├── OSDXMB/
    │   └── ART/ (artwork will be saved here)
    ├── DVD/ (PS2 games)
    │   ├── Game1.iso
    │   └── Game2.iso
    └── POPS/ (or __.POPS/; PS1 games for POPStarter; optional)
        ├── Game1.VCD
        └── Game2.VCD

## 🖼️ Artwork dimensions

Downloaded images are automatically resized to the dimensions used by OSD-XMB:

- `ICON0.PNG`: 128x128 pixels. The image is fitted inside a transparent square.
- `PIC1.PNG`: 640x448 pixels. The image is scaled to cover the target size and center-cropped.

PS1 artwork is saved under the disc serial extracted from each `.VCD`, alongside PS2 artwork, in `OSDXMB/ART/`.

# 🛠️ Building Binaries

# Install PyInstaller and dependencies
    pip install pyinstaller customtkinter Pillow requests PyYAML pycdlib

# Building executable on Windows
    pyinstaller --onefile --windowed --collect-all customtkinter --add-data "logo.png;." --name "PS2_OSD-XMB_Art_Fetcher" PS2_OSD-XMB_Art_Fetcher_GUI.py

# Building executable on macOS or Linux
    pyinstaller --onefile --windowed --collect-all customtkinter --add-data "logo.png:." --name "PS2_OSD-XMB_Art_Fetcher" PS2_OSD-XMB_Art_Fetcher_GUI.py

# 🧪 Running tests

Run the built-in tests with:

    python -m unittest discover -s tests

# 📦 Latest release

**v1.3.0** adds PlayStation 1 POPStarter VCD scanning and normalizes all downloaded artwork to the dimensions expected by OSD-XMB.

- PS1 serial extraction from POPStarter VCD images in `POPS/` and `__.POPS/`, with game-name lookup through DuckStation's database.
- `ICON0.PNG` is fitted to 128×128 with transparent padding; `PIC1.PNG` is scaled and center-cropped to 640×448.
- Artwork resizing applies to both PS1 and PS2 games in the CLI and GUI.
- Includes regression tests for VCD identification, serial normalization/database lookup, and image dimensions.

See the [v1.3.0 release notes](https://github.com/laurorual/PS2-OSD-XMB-Art-Fetcher/releases/tag/v1.3.0).

# 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs and issues
- Suggest new features
- Submit pull requests
- Improve documentation

# ⚠️ Notes

The first run will take longer as it builds the cache.

Some rare games might not be found in the databases.

Artwork quality and accuracy depends on Launchbox Games Database's files and/or SteamGridDB's community submissions.

# 🔗 Links

Launchbox Games Database: https://gamesdb.launchbox-app.com/

SteamGridDB: https://www.steamgriddb.com/

PCSX2 - PS2 emulator project: https://github.com/PCSX2/pcsx2

OSD-XMB - PS2 XMB: https://github.com/HiroTex/OSD-XMB
