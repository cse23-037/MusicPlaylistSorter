
import os

from authentication import login
from playlist import Song
from playlist_manager import PlaylistManager
from file_handler import save_playlists, load_playlists, export_playlists


# Define the locations used to store and export playlist data.
DATA_FILE = "data/playlists.json"
EXPORT_FILE = "data/exported_playlists.txt"

# Create the playlist manager.
manager = PlaylistManager()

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
    print("14. Exit")


def main():
    """
    Run the main Music Playlist Sorter application.
    """
    while True:
        display_menu()

        choice = input("\nEnter your choice (1-14): ").strip()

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

                if not song_name or not singer or not genre:
                    print("Song name, singer and genre cannot be empty.")
                else:
                    song = Song(song_name, singer, genre)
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
            save_data()
            print("Thank you for using Music Playlist Sorter!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 14.")


# Start the application only when this file is run directly.
if __name__ == "__main__":
    if login():
        main()
