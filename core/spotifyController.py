import asyncio

from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager

class SpotifyController:
    
    async def _get_session(self):
        manager = await (GlobalSystemMediaTransportControlsSessionManager.request_async())

        for session in manager.get_sessions():
            app_id = session.source_app_user_model_id or ""

            if "spotify" in app_id.lower():
                return session

        return None

    async def _execute(self, method):
        session = await self._get_session()

        if session is None:
            print("Spotify не найден")
            return False

        result = await getattr(session, method)()

        if not result:
            print("Spotify не выполнил команду")

        return result

    def _run(self, method):
        return asyncio.run(self._execute(method))

    def next_song(self):
        return self._run("try_skip_next_async")

    def previous_song(self):
        return self._run("try_skip_previous_async")

    def toggle_pause(self):
        return self._run("try_toggle_play_pause_async")


spotify = SpotifyController()