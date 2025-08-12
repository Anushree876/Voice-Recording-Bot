import sounddevice as sd
from scipy.io.wavfile import write
import datetime
import os
import winsound


import threading
import keyboard

fs=44100
seconds=5
is_recording=False
recording_thread=None
base_folder=r"C:\Users\abhig\task_recordings"


def start_recording():
    global is_recording,base_folder
    if is_recording:
        return
    is_recording=True
    winsound.Beep(1000,300)

    today_folder=datetime.datetime.now().strftime("%Y-%m-%d")
    today_folder_path=os.path.join(base_folder,today_folder)
    os.makedirs(today_folder_path,exist_ok=True)

    timestamp=datetime.datetime.now().strftime("%H-%M-%S")
    filename=f"recording_{timestamp}.wav"
    file_path=os.path.join(today_folder_path,filename)
    print("Recording started")
    myrecording=sd.rec(int(seconds*fs),samplerate=fs,channels=2)
    sd.wait()
    write(file_path,fs,myrecording)
    winsound.Beep(1000, 300)
    is_recording=False

def hotkey_handler():
    threading.Thread(target=start_recording).start()


print("Listening for ctrl + shift +1 ")
keyboard.add_hotkey('ctrl+shift+1',hotkey_handler)
keyboard.wait()
