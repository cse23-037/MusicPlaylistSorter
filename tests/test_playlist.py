
import unittest

from playlist import Song, Playlist
from playlist_manager import PlaylistManager


class TestPlaylist(unittest.TestCase):
    """
    Test the functionality of the Song, Playlist and PlaylistManager classes.
    """

    def test_add_song(self):
        """Check that a song can be added to a playlist."""
        playlist = Playlist("My Test Playlist")
        song = Song("Perfect", "Ed Sheeran", "Pop")

        playlist.add_song(song)

        self.assertEqual(len(playlist.songs), 1)
        self.assertEqual(playlist.songs[0].name, "Perfect")

    def test_add_invalid_song(self):
        """Check that only Song objects can be added to a playlist."""
        playlist = Playlist("My Test Playlist")

        with self.assertRaises(TypeError):
            playlist.add_song("Perfect")

    def test_remove_song(self):
        """Check that a song can be removed from a playlist."""
        playlist = Playlist("My Test Playlist")
        song = Song("Perfect", "Ed Sheeran", "Pop")

        playlist.add_song(song)
        result = playlist.remove_song("Perfect")

        self.assertTrue(result)
        self.assertEqual(len(playlist.songs), 0)

    def test_remove_missing_song(self):
        """Check that removing a missing song returns False."""
        playlist = Playlist("My Test Playlist")

        result = playlist.remove_song("Unknown Song")

        self.assertFalse(result)
        self.assertEqual(len(playlist.songs), 0)

    def test_get_song(self):
        """Check that a song can be found regardless of letter case."""
        playlist = Playlist("My Test Playlist")
        song = Song("Perfect", "Ed Sheeran", "Pop")
        playlist.add_song(song)

        result = playlist.get_song("perfect")

        self.assertIs(result, song)

    def test_update_song_details(self):
        """Check that a song's details can be updated."""
        song = Song("Perfect", "Ed Sheeran", "Pop")

        song.update_details("Shape of You", "Ed Sheeran", "Dance Pop")

        self.assertEqual(song.name, "Shape of You")
        self.assertEqual(song.singer, "Ed Sheeran")
        self.assertEqual(song.genre, "Dance Pop")

    def test_create_playlist(self):
        """Check that a new playlist can be created and stored."""
        manager = PlaylistManager()

        playlist = manager.create_playlist("Afrobeats")

        self.assertEqual(len(manager.playlists), 1)
        self.assertEqual(playlist.name, "Afrobeats")

    def test_empty_playlist_name(self):
        """Check that a playlist cannot be created with an empty name."""
        with self.assertRaises(ValueError):
            Playlist("")

    def test_empty_song_details(self):
        """Check that a song cannot have empty details."""
        with self.assertRaises(ValueError):
            Song("", "Ed Sheeran", "Pop")

    def test_rename_playlist(self):
        """Check that an existing playlist can be renamed."""
        manager = PlaylistManager()
        manager.create_playlist("Afrobeats")

        result = manager.rename_playlist("Afrobeats", "Gospel")

        self.assertTrue(result)
        self.assertEqual(manager.playlists[0].name, "Gospel")

    def test_delete_playlist(self):
        """Check that a playlist can be deleted from the manager."""
        manager = PlaylistManager()
        manager.create_playlist("Afrobeats")

        result = manager.delete_playlist("Afrobeats")

        self.assertTrue(result)
        self.assertEqual(len(manager.playlists), 0)

    def test_sort_playlists(self):
        """Check that playlists are arranged alphabetically by name."""
        manager = PlaylistManager()

        manager.create_playlist("Gospel")
        manager.create_playlist("Afrobeats")
        manager.create_playlist("Amapiano")

        manager.sort_playlists()

        playlist_names = [playlist.name for playlist in manager.playlists]

        self.assertEqual(
            playlist_names,
            ["Afrobeats", "Amapiano", "Gospel"]
        )

    def test_sort_songs(self):
        """Check that songs in a selected playlist are sorted alphabetically."""
        manager = PlaylistManager()
        playlist = manager.create_playlist("Afrobeats")

        playlist.add_song(Song("Calm Down", "Rema", "Afrobeats"))
        playlist.add_song(Song("Available", "P-Square", "Afrobeats"))
        playlist.add_song(Song("Essence", "Wizkid", "Afrobeats"))

        result = manager.sort_songs("Afrobeats")

        song_names = [song.name for song in playlist.songs]

        self.assertTrue(result)
        self.assertEqual(
            song_names,
            ["Available", "Calm Down", "Essence"]
        )

    def test_shuffle_songs(self):
        """Check that shuffling keeps all songs in the playlist."""
        manager = PlaylistManager()
        playlist = manager.create_playlist("Afrobeats")

        playlist.add_song(Song("Calm Down", "Rema", "Afrobeats"))
        playlist.add_song(Song("Available", "P-Square", "Afrobeats"))
        playlist.add_song(Song("Essence", "Wizkid", "Afrobeats"))

        result = manager.shuffle_songs("Afrobeats")

        song_names = [song.name for song in playlist.songs]

        self.assertTrue(result)
        self.assertEqual(
            sorted(song_names),
            ["Available", "Calm Down", "Essence"]
        )


if __name__ == "__main__":
    unittest.main()
