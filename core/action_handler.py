from core.actions import Actions
from core.spotifyController import spotify


class ActionHandler:
    def __init__(self):
        self.handlers = {
            Actions.NEXT_SONG: spotify.next_song,
            Actions.PREVIOUS_SONG: spotify.previous_song,
            Actions.STOP_SONG: spotify.toggle_pause,
        }


    def execute(self, action):
        handlers = self.handlers.get(action)

        if handlers is None:
            return None

        return handlers()