
import os

import pygame

from authentication import login
from playlist import Song
from playlist_manager import PlaylistManager
from file_handler import save_playlists, load_playlists, export_playlists
from music_player import MusicPlayer


# Define the locations used to store and export playlist data.
DATA_FILE = "data/playlists.json"
EXPORT_FILE = "data/exported_playlists.txt"

# Create the playlist manager.
manager = PlaylistManager()
player = MusicPlayer()

# Load previously saved playlists if a data file exists.
if os.path.exists(DATA_FILE):
    manager.playlists = load_playlists(DATA_FILE)


def find_playlist(playlist_name):
    """
    Find a playlist using its name, ignoring uppercase and lowercase differences.
    """
    for playlist in manager.playlists:
        if playlist.name.lower() == playlist_name.lower():
            return playlist

    return None


def save_data():
    """
    Save all current playlists to the JSON storage file.
    """
    save_playlists(manager.playlists, DATA_FILE)


def display_menu():
    """
    Display the main menu of the Music Playlist Sorter.
    """

    print("\n===== MUSIC PLAYLIST SORTER =====")
    print("1. Create a playlist")
    print("2. Display all playlists")
    print("3. Add a song")
    print("4. Edit song details")
    print("5. Rename a playlist")
    print("6. Delete a playlist")
    print("7. Remove a song")
    print("8. Find duplicate songs")
    print("9. Sort playlists alphabetically")
    print("10. Sort songs alphabetically")
    print("11. Shuffle songs")
    print("12. Export playlists to text file")
    print("13. Save playlists")
    print("14. Play a song")
    print("15. Pause playback")
    print("16. Resume playback")
    print("17. Stop playback")
    print("18. Exit")


def main():
    """
    Run the main Music Playlist Sorter application.
    """
    while True:
        display_menu()

        choice = input("\nEnter your choice (1-18): ").strip()

        if choice == "1":
            name = input("Enter playlist name: ").strip()

            if not name:
                print("Playlist name cannot be empty.")
            elif find_playlist(name):
                print("A playlist with that name already exists.")
            else:
                manager.create_playlist(name)
                save_data()
                print("Playlist created successfully!")


        elif choice == "2":

            manager.display_playlists()

            playlist_name = input("\nEnter a playlist name to view its songs (or press Enter to return): ").strip()

            if playlist_name:

                playlist = find_playlist(playlist_name)

                if playlist:

                    playlist.display_songs()

                else:

                    print("Playlist not found.")

        elif choice == "3":
            playlist_name = input("Enter the playlist name: ").strip()
            playlist = find_playlist(playlist_name)

            if playlist is None:
                print("Playlist not found. Please check the name.")
            else:
                song_name = input("Enter the song name: ").strip()
                singer = input("Enter the singer's name: ").strip()
                genre = input("Enter the song genre: ").strip()
                audio_file = input(
                    "Enter the audio file path (or press Enter to skip): "
                ).strip()

                if not audio_file:
                    audio_file = None

                if not song_name or not singer or not genre:
                    print("Song name, singer and genre cannot be empty.")
                else:
                    song = Song(song_name, singer, genre, audio_file)
                    playlist.add_song(song)

                    save_data()
                    print("Song added successfully!")

        elif choice == "4":
            playlist_name = input("Enter the playlist name: ").strip()
            old_song_name = input("Enter the current song name: ").strip()

            new_name = input("Enter the new song name: ").strip()
            new_singer = input("Enter the new singer: ").strip()
            new_genre = input("Enter the new genre: ").strip()

            if not all([new_name, new_singer, new_genre]):
                print("Song details cannot be empty.")
            elif manager.edit_song(
                playlist_name,
                old_song_name,
                new_name,
                new_singer,
                new_genre
            ):
                save_data()
                print("Song details updated successfully!")
            else:
                print("Playlist or song not found.")

        elif choice == "5":
            old_name = input("Enter the current playlist name: ").strip()
            new_name = input("Enter the new playlist name: ").strip()

            if not new_name:
                print("New playlist name cannot be empty.")
            elif manager.rename_playlist(old_name, new_name):
                save_data()
                print("Playlist renamed successfully!")
            else:
                print("Playlist not found.")

        elif choice == "6":
            name = input("Enter the playlist name to delete: ").strip()

            if manager.delete_playlist(name):
                save_data()
                print("Playlist and its songs deleted successfully!")
            else:
                print("Playlist not found.")

        elif choice == "7":
            playlist_name = input("Enter the playlist name: ").strip()
            song_name = input("Enter the song name to remove: ").strip()

            if manager.remove_song_from_playlist(playlist_name, song_name):
                save_data()
                print("Song removed successfully!")
            else:
                print("Playlist or song not found.")

        elif choice == "8":
            manager.find_duplicates()

        elif choice == "9":
            manager.sort_playlists()
            save_data()
            print("Playlists sorted alphabetically!")
            manager.display_playlists()

        elif choice == "10":
            playlist_name = input("Enter the playlist name: ").strip()

            if manager.sort_songs(playlist_name):
                save_data()
                print("Songs sorted alphabetically!")
                find_playlist(playlist_name).display_songs()
            else:
                print("Playlist not found.")

        elif choice == "11":
            playlist_name = input("Enter the playlist name: ").strip()

            if manager.shuffle_songs(playlist_name):
                save_data()
                print("Songs shuffled successfully!")
                find_playlist(playlist_name).display_songs()
            else:
                print("Playlist not found.")

        elif choice == "12":
            export_playlists(manager.playlists, EXPORT_FILE)
            print(f"Playlists exported successfully to {EXPORT_FILE}!")


        elif choice == "13":
            save_data()
            print("Playlists saved successfully!")

        elif choice == "14":
            playlist_name = input("Enter the playlist name: ").strip()
            playlist = find_playlist(playlist_name)

            if playlist is None:
                print("Playlist not found.")
            elif not playlist.songs:
                print("This playlist has no songs.")
            else:
                playlist.display_songs()

                song_name = input("Enter the song name to play: ").strip()

                selected_song = None

                for song in playlist.songs:
                    if song.name.lower() == song_name.lower():
                        selected_song = song
                        break

                if selected_song is None:
                    print("Song not found.")
                elif not selected_song.audio_file:
                    print("No audio file is assigned to this song.")
                elif not os.path.exists(selected_song.audio_file):
                    print("Audio file not found. Check the file path.")
                else:
                    try:
                        player.play_song(selected_song.audio_file)
                        print(f"Now playing: {selected_song.name}")
                    except pygame.error as error:
                        print(f"Unable to play this audio file: {error}")

        elif choice == "15":
                        player.pause_song()
                        print("Music paused.")

        elif choice == "16":
                        player.resume_song()
                        print("Music resumed.")

        elif choice == "17":
                        player.stop_song()
                        print("Music stopped.")


        elif choice == "18":
            save_data()
            print("Thank you for using Music Playlist Sorter!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 18.")


# Start the application only when this file is run directly.
if __name__ == "__main__":
    if login():
        main()
