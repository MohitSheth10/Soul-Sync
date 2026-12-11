"""LED control for Soul Sync.

NullLED does nothing, so the app runs on any computer with no hardware.
SerialLED sends one line of text per color change to a microcontroller over USB serial.

The color names and the "COLOR:name" message format below are an example.
Change them to match the program on the robot's microcontroller.
"""

EMOTION_COLORS = {
    "Happy": "yellow",
    "Sad": "blue",
    "Angry": "red",
    "Fear": "purple",
    "Surprise": "orange",
    "Disgust": "green",
    "Neutral": "white",
}


class NullLED:
    def show_emotion(self, emotion):
        pass

    def off(self):
        pass


class SerialLED:
    def __init__(self, port, baud=9600):
        import serial  # imported here so the no-hardware version never needs it

        self.link = serial.Serial(port, baud, timeout=1)

    def _send(self, color):
        self.link.write(f"COLOR:{color}\n".encode())

    def show_emotion(self, emotion):
        self._send(EMOTION_COLORS.get(emotion, "white"))

    def off(self):
        self._send("off")
        self.link.close()
