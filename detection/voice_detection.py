import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from core.events import Event

class VoiceDetector:
    def __init__(self, event_queue, stop_event, commands, model_path, sample_rate=16000):
        self.event_queue = event_queue
        self.stop_event = stop_event
        self.commands = commands
        self.sample_rate = sample_rate
        self.listening = True

        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, sample_rate)

    # Listener

    def enable_listening(self):
        self.listening = True
        print("Прослушивание включено")

    def disable_listening(self):
        self.listening = False
        print("Прослушивание выключено")

    # Main detection

    def _callback(self, indata, frames, time, status):

        if self.stop_event.is_set():
            raise sd.CallbackStop()
        
        if status:
            print(status)

        if self.recognizer.AcceptWaveform(bytes(indata)):
            result = json.loads(self.recognizer.Result())
            text = result.get("text", "").lower()

            if not text:
                return

            if not self.listening:
                if "подъем" in text:
                    self.event_queue.put((Event.VOICE_COMMAND, "ENABLE_LISTENING"))
                return

    
            for word, action in self.commands.items():
                if word in text:
                    print("MATCH:", word, "->", action)
                    if action == "STOP":
                        self.event_queue.put((Event.STOP, None))
                    else:
                        self.event_queue.put((Event.VOICE_COMMAND, action))

    def run(self):
        with sd.RawInputStream(
            samplerate=self.sample_rate,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=self._callback
        ):
            while not self.stop_event.is_set():
                sd.sleep(100)
