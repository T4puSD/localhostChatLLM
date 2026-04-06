import asyncio
import threading
from time import sleep

SPINNER_TEXT_SEQUENCE = [
    "| Loading",
    "/ Loading.",
    "- Loading..",
    "\\ Loading...",
    "| Loading....",
    "/ Loading.....",
    "- Loading......",
    "\\ Loading.......",
]
MAX_SPINNER_LENGTH = len(SPINNER_TEXT_SEQUENCE[-1]) + 1


class Spinner:
    """A spinner which supports synchronouse operations"""

    def __init__(
        self, text_sequence: list[str] | None = None, interval_sec: float = 1
    ) -> None:
        self.interval_sec = interval_sec
        self.text_sequence = (
            text_sequence if text_sequence is not None else SPINNER_TEXT_SEQUENCE
        )
        self._max_spinner_length = (
            (max(len(s) for s in text_sequence) + 1)
            if text_sequence is not None
            else MAX_SPINNER_LENGTH
        )
        self._stop_event = threading.Event()
        self._spinner_thread = None

    def _spin(self) -> None:
        """Run the spinner"""
        while not self._stop_event.is_set():
            for s in self.text_sequence:
                print(f"\r{s}".ljust(self._max_spinner_length, " "), end="", flush=True)
                sleep(self.interval_sec)

        print("\r" + " " * self._max_spinner_length + "\r", end="", flush=True)

    def start(self):
        if self._spinner_thread is None or not self._spinner_thread.is_alive():
            self._stop_event.clear()
            self._spinner_thread = threading.Thread(target=self._spin)
            self._spinner_thread.start()

    def stop(self):
        "Stop the spinner"
        self._stop_event.set()
        if self._spinner_thread:
            self._spinner_thread.join()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.stop()


class AsyncSpinner:
    """A Async spinner which supports asynchornouse operations"""

    def __init__(
        self, text_sequence: list[str] | None = None, interval_sec: float = 1
    ) -> None:
        self.interval_sec = interval_sec
        self.text_sequence = (
            text_sequence if text_sequence is not None else SPINNER_TEXT_SEQUENCE
        )
        self._max_spinner_length = (
            (max(len(s) for s in text_sequence) + 1)
            if text_sequence is not None
            else MAX_SPINNER_LENGTH
        )
        self._stop_event = asyncio.Event()
        self._spinner_task = None

    async def _spin(self) -> None:
        """Run the spinner"""
        while not self._stop_event.is_set():
            for s in self.text_sequence:
                print(f"\r{s}".ljust(self._max_spinner_length, " "), end="", flush=True)
                await asyncio.sleep(self.interval_sec)

    def start(self):
        if self._spinner_task is None or self._spinner_task.done:
            self._stop_event.clear()
            self._spinner_task = asyncio.create_task(self._spin())

    async def stop(self):
        "Stop the spinner"
        self._stop_event.set()
        if self._spinner_task and not self._spinner_task.done():
            try:
                await self._spinner_task
            except asyncio.CancelledError:
                pass
        print("\r" + " " * self._max_spinner_length + "\r", end="", flush=True)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.stop()


## Helper function for testing purpose
def _dummy_long_task_sync() -> str:
    sleep(3)
    return "Done"


def _test_sync():
    """Test synchronouse version"""
    s = Spinner(interval_sec=0.2)
    s.start()
    res = _dummy_long_task_sync()
    s.stop()
    print(res)


async def _dummy_long_task_async() -> str:
    await asyncio.sleep(3)
    return "Done"


async def _test_async():
    """Test Asynchronouse version"""
    s = AsyncSpinner(interval_sec=0.2)
    s.start()
    res = await _dummy_long_task_async()
    await s.stop()
    print(res)


if __name__ == "__main__":
    # _test_sync()
    asyncio.run(_test_async())
