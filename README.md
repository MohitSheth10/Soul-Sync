# Soul Sync: an Emotion Counselor Robot

A robot that reads your face and responds like a counselor, built for WRO Future Innovators.

More by Mohit: [AURA Humanoid](https://github.com/MohitSheth10/Humanoid-Bot) · [Rail-Guard](https://github.com/MohitSheth10/Rail-Guard) · Quorum (code not yet released) · [All projects](https://github.com/MohitSheth10?tab=repositories)

It recognizes you, reads your mood from your face, and talks with you about how you feel, using what you say now and what you said before. It won silver in the online round and bronze at regionals at the World Robot Olympiad (Future Innovators). It is aimed at teens and young adults.

## Team

I led a team of 3 and wrote the software (800+ lines of Python). My 2 other teammates designed the robot and built the hardware.

- Mohit Sheth: coder and team lead
- Teammate: designer
- Teammate: builder and hardware lead

## Results

- WRO Future Innovators: silver, online round
- WRO Future Innovators: bronze, regionals

## Features

- A face recognition model I built myself, with help from a mentor, that registers new users and recognizes returning ones
- Real-time emotion detection from the webcam
- Conversation that uses your detected emotion, what you say now and your past chats
- The lights change color to match the emotion
- Voice input to confirm your name
- Tkinter GUI for capturing face images and showing the conversation
- Saves new face data and conversation history locally
- 3D-printed body designed by the team

## How it works

1. The webcam captures your face and matches it against stored face data, or registers you as a new user if you're not recognized.
2. Voice input confirms your name.
3. The emotion model reads your current emotional state from your expression.
4. The surrounding colors shift to suit that emotion.
5. The robot starts a conversation using your emotion, your live input, and your stored history, offering support or asking questions.
6. All of this runs through a Tkinter GUI, which handles the face capture and displays the chat.

## Built with

Python, OpenCV (face recognition), Keras (emotion detection), Cohere (conversational AI), SQLite (conversation history), Tkinter (interface), SpeechRecognition and pyttsx3 (voice in and out).

## How to run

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

## Known limitations

- Responses can run long. Trimming them is a work in progress.
- The emotion model file is not included in this repo.
- Conversation needs an internet connection and a Cohere API key.

---

## 🤖 World Robot Olympiad (WRO) involvement

<img width="360" height="480" alt="The Soul Sync robot, with its screen showing the Soul Sync interface" src="https://github.com/user-attachments/assets/2f7c8fe5-b3fc-4dde-a5d4-943267378b97" />

This started as my WRO project. After the competition, the organizers invited me back to join the event coordination team. I worked with fellow team members to organize and run the event, and collaborated with judges to evaluate 42 of the participating teams, helping troubleshoot issues for participants along the way.

I also gave the WRO closing speech. The next day I was invited to shadow-judge 12 projects, giving the judges feedback and learning how projects are graded. I discussed projects with several judges and sat in on the final meeting where the 6 teams qualifying for nationals were decided.
