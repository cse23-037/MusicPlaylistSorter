import random
class PlaylistManager:
    """
    Manages multiple music playlists.
    """

    def __init__(self):
        """
        Initialise an empty collection of playlists.
        """
        self.playlists = []

    def create_playlist(self, name):
        """
        Create a new playlist and add it to the collection.
        """
        from playlist import Playlist

        new_playlist = Playlist(name)
        self.playlists.append(new_playlist)

        return new_playlist

    def display_playlists(self):
        """
        Display the names of all playlists.
        """
        if not self.playlists:
            print("No playlists available.")
            return

        for playlist in self.playlists:
            print(f"Playlist: {playlist.name}")

    def rename_playlist(self, old_name, new_name):
        """
        Rename an existing playlist.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == old_name.lower():
                playlist.name = new_name
                return True

        return False

    def delete_playlist(self, name):
        """
        Delete a playlist and all songs stored inside it.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == name.lower():
                self.playlists.remove(playlist)
                return True

        return False

    def sort_playlists(self):
        """
        Sort all playlists alphabetically by their names.
        """
        self.playlists.sort(key=lambda playlist: playlist.name.lower())

    def sort_songs(self, playlist_name):
        """
        Sort songs alphabetically by their names in a selected playlist.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == playlist_name.lower():
                playlist.songs.sort(key=lambda song: song.name.lower())
                return True

        return False

    def shuffle_songs(self, playlist_name):
        """
        Shuffle songs randomly within a selected playlist.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == playlist_name.lower():
                random.shuffle(playlist.songs)
                return True

        return False

    def find_duplicates(self):
        """
        Find duplicate songs across playlists and display
        the playlists containing each duplicate.
        """
        song_locations = {}

        for playlist in self.playlists:
            for song in playlist.songs:
                song_name = song.name.lower()

                if song_name not in song_locations:
                    song_locations[song_name] = {
                        "name": song.name,
                        "playlists": set()
                    }

                song_locations[song_name]["playlists"].add(playlist.name)

        duplicates_found = False

        for song in song_locations.values():
            if sum(
                1 for playlist in self.playlists
                for item in playlist.songs
                if item.name.lower() == song["name"].lower()
            ) > 1:
                duplicates_found = True
                print(f"\nDuplicate song: {song['name']}")
                print("Found in:")

                for playlist_name in sorted(song["playlists"]):
                    print(f"- {playlist_name}")

        if not duplicates_found:
            print("No duplicate songs found.")

    def remove_song_from_playlist(self, playlist_name, song_name):
        """
        Remove a specific song from a selected playlist.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == playlist_name.lower():
                return playlist.remove_song(song_name)

        return False

    def edit_song(self, playlist_name, old_song_name, new_name, new_singer, new_genre):
        """
        Edit the details of a song in a selected playlist.
        """
        for playlist in self.playlists:
            if playlist.name.lower() == playlist_name.lower():
                for song in playlist.songs:
                    if song.name.lower() == old_song_name.lower():
                        song.update_details(new_name, new_singer, new_genre)
                        return True

        return False