import json
from playlist import Song, Playlist


def save_playlists(playlists, filename):
    """
    Save playlists and their songs to a JSON file.
    """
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
    Load playlists and their songs from a JSON file.
    """
    playlists = []

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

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