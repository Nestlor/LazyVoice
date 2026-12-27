import yaml
import threading
from queue import Queue, Empty
from threading import Event as ThreadEvent

from core.action_handler import ActionHandler
from detection.voice_detection import VoiceDetector
from router.router import Router
from executor.launcher import Launcher
from executor.debounce import Debounce
from core.events import Event
from core.actions import Actions


event_queue = Queue()
stop_event = ThreadEvent()

config = yaml.safe_load(open("config/config.yaml", encoding="utf-8"))

voice = VoiceDetector(
    event_queue,
    stop_event,
    config["voice_commands"],
    config["voice"]["model_path"],
    config["voice"]["sample_rate"]
)

router = Router()
launcher = Launcher(config["apps"], Debounce())

action_handler = ActionHandler()

voice_thread = threading.Thread(target=voice.run)
voice_thread.start()


print("Voice detector started")

print("Say 'stop' to stop the programm or press CTRL+C")

try:
    while not stop_event.is_set():
        try: 
            event, payload = event_queue.get(timeout=0.2)
        except Empty:
            continue

        print("EVENT:", event, "PAYLOAD:", payload)
    
        if event == Event.STOP:
            print("Voice stop command received")
            stop_event.set()
            break

        action = router.route(event, payload)

        if action is None:
            print("Unknown action")
            continue

        print("ACTION:", action)

        if action == Actions.DISABLE_LISTENING:
            voice.disable_listening()
            continue
        if action == Actions.ENABLE_LISTENING:
            voice.enable_listening()
            continue

        if action in (
            Actions.NEXT_SONG,
            Actions.PREVIOUS_SONG,
            Actions.STOP_SONG,
        ):
            result = action_handler.execute(action)
            print("Spotify answer:", result)

        else:
            launcher.execute(action)
            
            
except KeyboardInterrupt:
    print("\n Program stopping detected")
    stop_event.set()
    
voice_thread.join()
print("Program stopped")