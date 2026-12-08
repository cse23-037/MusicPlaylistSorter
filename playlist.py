
import random


class Song:
    """
    Represents an individual song in the music playlist system.
    """

    def __init__(self, name, singer, genre, audio_file=None):
        """
        Initialise a song with its details.
        """
        if not name.strip():
            raise ValueError("Song name cannot be empty.")

        if not singer.strip():
            raise ValueError("Singer name cannot be empty.")

        if not genre.strip():
            raise ValueError("Song genre cannot be empty.")

        self.name = name
        self.singer = singer
        self.genre = genre
        self.audio_file = audio_file

    def update_details(self, name, singer, genre):
        """
        Update the details of an existing song.
        """
        if not name.strip() or not singer.strip() or not genre.strip():
            raise ValueError("Song details cannot be empty.")

        self.name = name
        self.singer = singer
        self.genre = genre


class Playlist:
    """
    Represents a playlist containing multiple Song objects.
    """

    def __init__(self, name):
        """
        Initialise a playlist with an empty song collection.
        """
        if not name.strip():
            raise ValueError("Playlist name cannot be empty.")

        self.name = name
        self.songs = []

    def add_song(self, song):
        """
        Add a Song object to the playlist.
        """
        if not isinstance(song, Song):
            raise TypeError("Only Song objects can be added to a playlist.")

        self.songs.append(song)

    def get_song(self, song_name):
        """
        Find a song by name, ignoring uppercase and lowercase differences.
        """
        for song in self.songs:
            if song.name.lower() == song_name.lower():
                return song

        return None

    def remove_song(self, song_name):
        """
        Remove a song from the playlist using its name.
        """
        song = self.get_song(song_name)

        if song:
            self.songs.remove(song)
            return True

        return False

    def display_songs(self):
        """
        Display the songs contained in the playlist.
        """
        print(f"\nPlaylist: {self.name}")

        if not self.songs:
            print("This playlist has no songs.")
            return

        for song in self.songs:
            print(f"Song: {song.name}")
            print(f"Singer: {song.singer}")
            print(f"Genre: {song.genre}")
            print("----------------------")

    def sort_songs(self):
        """
        Sort songs alphabetically by their names.
        """
        self.songs.sort(key=lambda song: song.name.lower())

    def shuffle_songs(self):
        """
        Randomly shuffle the songs in the playlist.
        """
        random.shuffle(self.songs)
