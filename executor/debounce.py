import time

class Debounce:
    def __init__(self, delay=3):
        self.delay = delay
        self.last = {}

    def allow(self, key):
        now = time.time()
        if now - self.last.get(key, 0) > self.delay:
            self.last[key] = now
            return True
        return False