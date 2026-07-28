# BPM-classifier


A simple Python script to scan a folder of audio files, estimate the BPM using `librosa`, and write the BPM into MP3 metadata using `mutagen`.

## Features

- Supports `.mp3`, `.wav`, `.flac`, `.ogg`, and `.m4a` files
- Calculates tempo using `librosa`
- Writes BPM metadata to MP3 files using ID3 `TBPM`

## Requirements

- Python 3.8+ recommended
- `mutagen`
- `pydub`
- `librosa`

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the environment:
   - Windows:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - macOS / Linux:
     ```bash
     source venv/bin/activate
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Update `FOLDER_PATH` in `Main.py` to point to the folder containing your songs.
2. Run the script:
   ```bash
   python Main.py
   ```

## Notes

- BPM metadata is only written for MP3 files.
- Non-MP3 files are processed for BPM detection, but metadata writing is not implemented for those formats.
- If you need support for additional metadata formats, extend `write_bpm_to_metadata()`.
