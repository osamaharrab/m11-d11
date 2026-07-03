"""Autograder conftest. Resolves imports from the repo root.

`app.py` lives at the repo root (one level above this `tests/` folder),
so we add the parent directory to sys.path before any tests import it.
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


# Starlette's TestClient schedules work onto an event loop in another thread.
# In this runner, selector wakeups can be missed, so poll briefly instead of
# allowing the test loop to sleep forever.
class _PollingSelectorEventLoop(asyncio.SelectorEventLoop):
    def _run_once(self):
        timer = None
        if not self._ready:
            timer = self.call_later(0.01, lambda: None)
        try:
            super()._run_once()
        finally:
            if timer is not None:
                timer.cancel()


class _PollingEventLoopPolicy(asyncio.DefaultEventLoopPolicy):
    def new_event_loop(self):
        return _PollingSelectorEventLoop()


asyncio.set_event_loop_policy(_PollingEventLoopPolicy())
