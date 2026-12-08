
import json
import os

from playlist import Song, Playlist


def save_playlists(playlists, filename):
    """
    Convert playlist objects into JSON data and save them to a file.
    """
    # Create the destination directory if it does not exist.
    directory = os.path.dirname(filename)

    if directory:
        os.makedirs(directory, exist_ok=True)

    data = []

    for playlist in playlists:
        playlist_data = {
            "name": playlist.name,
            "songs": []
        }

        for song in playlist.songs:
            song_data = {
                "name": song.name,
                "singer": song.singer,
                "genre": song.genre,
                "audio_file": song.audio_file
            }

            playlist_data["songs"].append(song_data)

        data.append(playlist_data)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_playlists(filename):
    """
    Read playlist data from JSON and reconstruct Playlist and Song objects.
    """
    playlists = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"The playlist data file contains invalid JSON: {filename}"
        ) from error

    for playlist_data in data:
        playlist = Playlist(playlist_data["name"])

        for song_data in playlist_data["songs"]:
            song = Song(
                song_data["name"],
                song_data["singer"],
                song_data["genre"],
                song_data.get("audio_file")
            )

            playlist.add_song(song)

        playlists.append(playlist)

    return playlists


def export_playlists(playlists, filename):
    """
    Export playlists and their songs into a readable text file.
    """
    # Create the destination directory if it does not exist.
    directory = os.path.dirname(filename)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as file:

        for playlist in playlists:
            file.write(f"Playlist: {playlist.name}\n")
            file.write("=" * 40 + "\n")

            if not playlist.songs:
                file.write("No songs in this playlist.\n")

            for song in playlist.songs:
                file.write(f"Song: {song.name}\n")
                file.write(f"Singer: {song.singer}\n")
                file.write(f"Genre: {song.genre}\n")
                file.write("-" * 30 + "\n")

            file.write("\n")
