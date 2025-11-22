import queue
import sounddevice as sd # pyright: ignore[reportMissingImports]
from vosk import Model, KaldiRecognizer # pyright: ignore[reportMissingImports]
import pyttsx3 # pyright: ignore[reportMissingImports]
import json
import datetime
model = Model("model")
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()
def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))
    def process_query(query):
        query = query.lower()
        if "time" in query:
            now = datetime.datetime.now().strftime("%H:%M")
            response = f"The curent time is {now}."
        elif "date" in query:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            response = f"Today's date is {today}."
        else:
            response = "I'm sorry, I didn't understand that."
        return response
