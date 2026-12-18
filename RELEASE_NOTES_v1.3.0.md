# PS2 OSD-XMB Art Fetcher v1.3.0

This release adds PlayStation 1 POPStarter support and makes downloaded artwork match the dimensions expected by OSD-XMB.

## What's new

- Scan PlayStation 1 POPStarter `.VCD` images stored in `POPS/` or `__.POPS/`.
- Identify the disc serial from the POPStarter VCD data, with a filename fallback when the boot data does not expose a standard serial.
- Look up PS1 titles using DuckStation's game database, cached locally after the first download.
- Save PS1 artwork under `OSDXMB/ART/<serial>/`, alongside PS2 artwork.
- Resize `ICON0.PNG` to 128×128 using aspect-fit and transparent padding.
- Resize `PIC1.PNG` to 640×448 using cover scaling and a centered crop.
- Apply the same artwork sizing to PS1 and PS2 downloads in both the command-line and GUI applications.

## Validation

- Unit tests cover POPStarter VCD serial extraction, DuckStation serial normalization and lookup, and output image dimensions.
- GitHub Actions compiles both application entry points and runs the unit test suite.
- The Windows GUI executable is built from this tag using PyInstaller, including CustomTkinter resources, and published with its SHA-256 checksum.
- The release workflow validates the numeric version and checks locally fetched Git tags before publishing, so it will never overwrite an existing version.

The Windows package is built on GitHub Actions and includes a SHA-256 sidecar file for integrity verification.

The publish job treats an absent tag as the expected first-release state and rejects only an existing tag.
