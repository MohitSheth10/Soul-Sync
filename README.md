# Soul Sync: an Emotion Counselor Robot

**A robot that reads your face and responds like a counselor, built for WRO Future Innovators.**

More by Mohit: [AURA Humanoid](https://github.com/MohitSheth10/Humanoid-Bot) · [Rail-Guard](https://github.com/MohitSheth10/Rail-Guard) · Quorum (code not yet released) · [All projects](https://github.com/MohitSheth10?tab=repositories)

A robot that recognizes who you are, reads how you're feeling from your face, and holds a supportive conversation shaped by your emotion, what you say, and what you've said before. Built for the World Robot Olympiad (Future Innovators), where it won **silver in the online round** and **bronze at regionals**. It's aimed at teens and young adults.

## 👥 Team

I led a team of 3 and wrote the software (800+ lines of Python). My 2 other teammates designed the robot and built the hardware.

- Mohit Sheth: coder and team lead
- Teammate: designer
- Teammate: builder and hardware lead

## 🏅 Results

- WRO Future Innovators: silver, online round
- WRO Future Innovators: bronze, regionals

## 🔍 Features

- 🧑 Custom face recognition model, which I built myself while learning from a mentor, to register new users and recognize returning ones
- 😊 Machine learning emotion detection from the webcam, in real time
- 💬 Conversational AI that responds based on your detected emotion, what you're saying right now, and your past conversations
- 🌈 Changes the surrounding colors to match the detected emotion
- 🎤 Voice input to confirm the user's name via microphone
- 🖼️ Tkinter GUI for capturing face images and displaying the conversation
- 🔁 Automatically updates and saves new face data and conversation history, stored locally
- 🖨️ Full body is 3D printed and designed by the team

## How it works

1. The webcam captures your face and matches it against stored face data, or registers you as a new user if you're not recognized.
2. Voice input confirms your name.
3. The emotion model reads your current emotional state from your expression.
4. The surrounding colors shift to suit that emotion.
5. The robot starts a conversation using your emotion, your live input, and your stored history, offering support, asking questions, or just talking through how you're feeling.
6. All of this runs through a Tkinter GUI, which handles the face capture and displays the chat.

## 🛠 Built With

Python, OpenCV (face recognition), Keras (emotion detection), Cohere (conversational AI), SQLite (conversation history), Tkinter (interface), SpeechRecognition and pyttsx3 (voice in and out).

## ▶️ How to Run

There are two versions of the app. Both use the same code. The only difference is the LEDs.

| File | Use it when |
|---|---|
| `soul_sync.py` | You have no robot hardware. This is the one to use if you forked the repo. |
| `soul_sync_hardware.py` | The robot's LED controller is plugged in over USB. |

### Set up (Windows, Mac or Linux)

1. Install Python 3.10 or newer.
2. Download the project and open a terminal in its folder.
3. Create a virtual environment (a private copy of Python for this project):
   - Windows: `python -m venv venv`, then `venv\Scripts\activate`
   - Mac or Linux: `python3 -m venv venv`, then `source venv/bin/activate`
4. Install the libraries: `pip install -r requirements.txt`
   - If `pyaudio` fails to install on Windows, run `pip install pipwin` and then `pipwin install pyaudio`.
5. Get a Cohere API key and set it:
   - Windows: `set COHERE_API_KEY=your-key`
   - Mac or Linux: `export COHERE_API_KEY=your-key`
6. Put your trained emotion model file next to the code, named `emotion_detection_model.h5`. It is not in this repo. Without it the app still runs and treats every emotion as Neutral.
7. Run `python soul_sync.py`.

### Optional settings (environment variables)

- `EMOTION_MODEL_PATH`: where the emotion model file is (default `emotion_detection_model.h5`)
- `CAMERA_INDEX`: which camera to use (default `0`; try `1` for an external webcam)

### With the robot's LEDs

Plug in the LED controller, set `SERIAL_PORT` to its port (for example `COM3` on Windows or `/dev/ttyUSB0` on Linux), then run `python soul_sync_hardware.py`.

The color names and the `COLOR:name` message in `led.py` are an example. Change them to match the program on your own microcontroller.

On Linux the `keyboard` library needs administrator rights (`sudo`) to read the space bar.

`FinalFaceBot(voice_input).py` is a separate program that handles face registration and voice name confirmation.

## ⚠️ Known Limitations

- Responses can run long. Trimming them is a work in progress.
- The emotion model file is not included in this repo.
- Conversation needs an internet connection and a Cohere API key.

---

## 🤖 World Robot Olympiad (WRO) involvement

<img width="360" height="480" alt="The Soul Sync robot, with its screen showing the Soul Sync interface" src="https://github.com/user-attachments/assets/2f7c8fe5-b3fc-4dde-a5d4-943267378b97" />

This started as my WRO project. After the competition, the organizers invited me back to join the event coordination team. I worked with fellow team members to organize and run the event, and collaborated with judges to evaluate 42 of the participating teams, helping troubleshoot issues for participants along the way.

I also gave the WRO closing speech. The next day I was invited to shadow-judge 12 projects, giving the judges feedback and learning how projects are graded. I discussed projects with several judges and sat in on the final meeting where the 6 teams qualifying for nationals were decided.
