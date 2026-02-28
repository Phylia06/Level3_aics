from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC, error
from mutagen.mp3 import MP3

def set_metadata(file_path, metadata):
    """
    Modifies or adds metadata in a music file.

    :param file_path: Path to the music file.
    :param metadata: Dictionary of metadata tags to update or add.
                     For adding album art, use the key 'APIC' with the value being a file path to the image.
    """
    try:
        # Attempt to load the file with EasyID3 (textual metadata)
        try:
            audio = EasyID3(file_path)
        except error:
            audio = MP3(file_path, ID3=ID3)
            audio.add_tags(ID3=file_path)  # Add ID3 tags if missing

        # Update textual metadata
        for tag, value in metadata.items():
            if tag.lower() != "apic":  # Handle album art separately
                if tag in EasyID3.valid_keys.keys():
                    audio[tag] = value
                else:
                    print(f"Unsupported tag: {tag}")

        # Save textual metadata in ID3v2.3 format
        audio.save(v2_version=3)

        # Handle album art
        if "APIC" in metadata:
            with open(metadata["APIC"], "rb") as img:
                mp3_audio = MP3(file_path, ID3=ID3)
                mp3_audio.tags.add(
                    APIC(
                        encoding=3,  # UTF-8 encoding
                        mime="image/jpeg",  # MIME type
                        type=3,  # Front cover
                        desc="Cover",
                        data=img.read(),
                    )
                )
                mp3_audio.save(v2_version=3)  # Save album art in ID3v2.3 format

        print(f"Metadata updated for {file_path}")
    except Exception as e:
        print(f"Failed to update metadata: {e}")

# Example usage
file_path = "music.mp3"
metadata = {
    "artist": "Jamie",
    "album": "Prince with the Python",
    "title": "Rich Flex",
    "genre": "HipHop",
    "APIC": "test_cover.jpg",  # Path to the album art image
}

set_metadata(file_path, metadata)
import os
import re

m4a_regex=re.compile(r'.*\.mp3$')
list_of_files = os.listdir()
list_of_m4a=[f for f in list_of_files if m4a_regex.match(f)]

for f in list_of_m4a:
    title,artist= f.split("~")
    metadata_dict={
    "artist": artist,
    "album": "Prince with the Python",
    "title": title,
    "genre": "HipHop",
    "APIC": "test_cover.jpg", 
    }
    artist=artist.split('.')[0]
