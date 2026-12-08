
import pygame


class MusicPlayer:
    """
    Handles playing, pausing, resuming and stopping music.
    """

    def __init__(self):
        """
        Initialise the Pygame music player.
        """
        self.initialised = False

        try:
            pygame.mixer.init()
            self.initialised = True
        except pygame.error as error:
            print(f"Unable to initialise the music player: {error}")

    def play_song(self, file_path):
        """
        Load and play a selected audio file.1
        """
        if not self.initialised:
            print("Music player is not available.")
            return

        if not file_path:
            print("Audio file path cannot be empty.")
            return

        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

    def pause_song(self):
        """
        Pause the currently playing song.
        """
        if self.initialised:
            pygame.mixer.music.pause()

    def resume_song(self):
        """
        Resume a paused song.
        """
        if self.initialised:
            pygame.mixer.music.unpause()

    def stop_song(self):
        """
        Stop the currently playing song.
        """
        if self.initialised:
            pygame.mixer.music.stop()

    def close(self):
        """
        Shut down the Pygame music mixer.
        """
        if self.initialised:
            pygame.mixer.quit()
            self.initialised = False
