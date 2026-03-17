import whisper
import subprocess
import os

model = whisper.load_model("base")

def convert_audio_to_text(audio_path):

    wav_path = audio_path.replace(".webm", ".wav")

    subprocess.run(["ffmpeg", "-i", audio_path, wav_path])

    result = model.transcribe(wav_path)

    os.remove(wav_path)

    return result["text"]