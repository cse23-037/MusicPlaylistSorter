import unittest
import os
import tempfile

from playlist import Song, Playlist
from file_handler import save_playlists, load_playlists, export_playlists

class TestFileHandler(unittest.TestCase):
    """
    Test saving, loading and exporting playlist data.
    """

    def test_save_and_load_playlists(self):
        """
        Check that playlists and their songs can be saved and loaded.
        """
        playlist = Playlist("Afrobeats")
        playlist.add_song(Song("Calm Down", "Rema", "Afrobeats"))

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "playlists.json")

            save_playlists([playlist], filename)
            loaded_playlists = load_playlists(filename)

            self.assertEqual(len(loaded_playlists), 1)
            self.assertEqual(loaded_playlists[0].name, "Afrobeats")
            self.assertEqual(loaded_playlists[0].songs[0].name, "Calm Down")

    def test_export_playlists(self):
                """
                Check that playlists can be exported into a readable text file.
                """
                playlist = Playlist("Gospel")
                playlist.add_song(Song("Way Maker", "Sinach", "Gospel"))

                with tempfile.TemporaryDirectory() as temp_dir:
                    filename = os.path.join(temp_dir, "export.txt")

                    export_playlists([playlist], filename)

                    with open(filename, "r", encoding="utf-8") as file:
                        content = file.read()

                    self.assertIn("Playlist: Gospel", content)
                    self.assertIn("Song: Way Maker", content)
                    self.assertIn("Singer: Sinach", content)
                    self.assertIn("Genre: Gospel", content)