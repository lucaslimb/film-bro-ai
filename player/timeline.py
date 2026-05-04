class TimelineController:
    def __init__(self, player):
        self.player = player

    def get_current_timestamp(self):
        return self.player.get_time()