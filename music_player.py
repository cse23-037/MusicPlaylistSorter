
import pygame


class MusicPlayer:
    """
    Handles playing, pausing, resuming and stopping music.
    """

    def __init__(self):
        """
        Initialise the pygame music player.
        """
        pygame.mixer.init()

    def play_song(self, file_path):
        """
        Load and play a selected audio file.
        """
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

    def pause_song(self):
        """
        Pause the currently playing song.
        """
        pygame.mixer.music.pause()

    def resume_song(self):
        """
        Resume a paused song.
        """
        pygame.mixer.music.unpause()

    def stop_song(self):
        """
        Stop the currently playing song.
        """
        pygame.mixer.music.stop()
