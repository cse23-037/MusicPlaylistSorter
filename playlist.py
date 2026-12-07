
class Song:
    def __init__(self, name, singer, genre, audio_file=None):
        self.name = name
        self.singer = singer
        self.genre = genre

        self.audio_file = audio_file

    def update_details(self, name, singer, genre):
        self.name = name
        self.singer = singer
        self.genre = genre


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def remove_song(self, song_name):
        for song in self.songs:
            if song.name.lower() == song_name.lower():
                self.songs.remove(song)
                return True
        return False

    def display_songs(self):
        print(f"\nPlaylist: {self.name}")

        if not self.songs:
            print("This playlist has no songs.")
            return

        for song in self.songs:
            print(f"Song: {song.name}")
            print(f"Singer: {song.singer}")
            print(f"Genre: {song.genre}")
            print("----------------------")
