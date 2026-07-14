import os
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, TBPM
from mutagen.mp3 import MP3
from pydub import AudioSegment
import librosa

# Folder containing songs
FOLDER_PATH = r"C:\Songs"

SUPPORTED_FORMATS = (".mp3", ".wav", ".flac", ".ogg", ".m4a")


def calculate_bpm(file_path):
    try:
        # Load audio with librosa
        y, sr = librosa.load(file_path, sr=None, mono=True)

        # Estimate tempo
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)

        return round(float(tempo))
    except Exception as e:
        print(f"Failed to calculate BPM for {file_path}: {e}")
        return None


def write_bpm_to_metadata(file_path, bpm):
    try:
        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".mp3":
            audio = MP3(file_path, ID3=ID3)

            if audio.tags is None:
                audio.add_tags()

            audio.tags.delall("TBPM")
            audio.tags.add(TBPM(encoding=3, text=str(bpm)))
            audio.save()

            print(f"Added BPM {bpm} to {os.path.basename(file_path)}")

        else:
            print(f"Metadata writing not implemented for {extension}")

    except Exception as e:
        print(f"Failed to write BPM for {file_path}: {e}")


for root, dirs, files in os.walk(FOLDER_PATH):
    for file in files:
        if file.lower().endswith(SUPPORTED_FORMATS):
            path = os.path.join(root, file)

            print(f"Processing: {file}")

            bpm = calculate_bpm(path)

            if bpm:
                write_bpm_to_metadata(path, bpm)

print("Finished.")