import os
import psutil

class Launcher:
    def __init__(self, apps, debounce):
        self.apps = apps
        self.debounce = debounce

    def _is_running(self, exe_name):
        return any(
            p.info["name"] == exe_name
            for p in psutil.process_iter(["name"])
        )

    def execute(self, action):
        app_key = action.value
        path = self.apps.get(app_key)

        print("EXECUTE:", app_key)
        print("PATH:", path)

        if not path:
            print("Path not found")
            return

        if not self.debounce.allow(app_key):
            print("Debounce blocked")
            return

        try:
            if "://" in path:
                os.startfile(path)
                print("Launched protocol:", path)
                return

            if not os.path.exists(path):
                print("File does not exists:", path)
                return

            os.startfile(path)
            print("Launched:", app_key)

        except Exception as e:
            print("Launch error:", e)