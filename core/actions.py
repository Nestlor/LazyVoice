from enum import Enum

class Actions(Enum):
    OPEN_OVERWATCH = "overwatch"
    OPEN_OSU = "osu"
    OPEN_BROWSER = "browser"
    OPEN_DOTA = "dota"
    OPEN_ROBLOX = "roblox"
    OPEN_SPOTIFY = "spotify"
    NEXT_SONG = "next"
    PREVIOUS_SONG = "previous"
    STOP_SONG = "pause"


    ENABLE_LISTENING = "listening"
    DISABLE_LISTENING = "disable_listening"