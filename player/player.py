import vlc


class FilmPlayer:
    def __init__(self, video_path: str):
        # Disable hardware acceleration to avoid codec issues
        self.instance = vlc.Instance('--avcodec-hw=none')
        self.player = self.instance.media_player_new()

        media = self.instance.media_new(video_path)
        self.player.set_media(media)

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def get_time(self):
        return self.player.get_time()

    def set_time(self, timestamp_ms):
        self.player.set_time(timestamp_ms)

    def seek_forward(self, seconds=10):
        current = self.get_time()
        self.set_time(current + (seconds * 1000))

    def seek_backward(self, seconds=10):
        current = self.get_time()
        new_time = max(0, current - (seconds * 1000))
        self.set_time(new_time)

    def is_playing(self):
        return self.player.is_playing()