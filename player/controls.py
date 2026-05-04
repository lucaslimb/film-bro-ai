import keyboard
import threading

class ControlManager:
    def __init__(self):
        self.pending_action = None
        self.lock = threading.Lock()
        self._setup_keyboard_hooks()

    def _setup_keyboard_hooks(self):
        """Set up keyboard event listeners"""
        keyboard.on_press_key('space', lambda e: self._queue_action('pause_resume'))
        keyboard.on_press_key('right', lambda e: self._queue_action('forward'))
        keyboard.on_press_key('left', lambda e: self._queue_action('backward'))
        keyboard.on_press_key('q', lambda e: self._queue_action('quit'))

    def _queue_action(self, action):
        """Queue an action to be processed"""
        with self.lock:
            self.pending_action = action

    def handle_input(self, player):
        """Process pending keyboard actions"""
        with self.lock:
            action = self.pending_action
            self.pending_action = None

        if action == "pause_resume":
            player.pause()
            return "pause_resume"
        elif action == "forward":
            player.seek_forward(10)
            return "forward"
        elif action == "backward":
            player.seek_backward(10)
            return "backward"
        elif action == "quit":
            player.stop()
            return "quit"

        return None