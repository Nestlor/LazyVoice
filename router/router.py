from core.events import Event
from core.actions import Actions

class Router:
    def route(self, event, payload):
        if event == Event.VOICE_COMMAND:
            return Actions[payload]
        return None