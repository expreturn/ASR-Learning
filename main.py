import numpy as np
import soundfile as sf
import whisper
import time
import os

# audio loding 
def load_audio(path):
    audio, sample_rate = sf.read(path)
    return audio, sample_rate

# silence removal
def remove_silence(audio, sample_rate, threshold = 0.01):

    all_rms = []
    for i in  range(int(len(audio)/sample_rate)+1):
        chunk = audio[sample_rate*i:sample_rate*(i+1)]
        chunk_rms = np.sqrt(np.mean(chunk**2))
        all_rms.append(chunk_rms)

    louder = []
    quiet = []
    for i in range(len(all_rms)):
        if all_rms[i] <= threshold:
            quiet.append(i)
        else:
            louder.append(i)

    clean_chunks = []
    for i in louder:
        clean_chunk = audio[sample_rate*i:min(sample_rate*(i+1), len(audio))]
        clean_chunks.append(clean_chunk)
    clean_audio = np.concatenate(clean_chunks)
    return clean_audio

# whisper transcription 
def transcribe_audio(model, audio_path):
    result = model.transcribe(audio_path, language = "en", word_timestamps = True)
    return result

# renaming
def renaming(audio_path):
    file_name = os.path.splitext(os.path.basename(audio_path))[0]
    clean_path = f"clean_{file_name}.wav"
    return clean_path

# srt generation
def make_srt(result, file_name):
    
    clean_srt = ""
    for i, segment in enumerate(result["segments"]):
        # Start time calculation 
        start = segment["start"]
        start_hours = int(start // 3600)
        start_minutes = int((start % 3600) // 60)
        start_seconds = int(start % 60)
        start_millis = int((start - int(start)) * 1000)

        start_str = f"{start_hours:02d}:{start_minutes:02d}:{start_seconds:02d},{start_millis:03d}"
    
        # End time calculaton 
        end = segment["end"]
        end_hours = int(end // 3600)
        end_minutes = int((end % 3600) // 60)
        end_seconds = int(end % 60)
        end_millis = int((end - int(end)) * 1000)

        end_str = f"{end_hours:02d}:{end_minutes:02d}:{end_seconds:02d},{end_millis:03d}"
        clean_srt += str(i + 1) + "\n"
        clean_srt += start_str + " --> " + end_str + "\n" 
        clean_srt += segment["text"] + "\n\n"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(clean_srt)

# audio loading
audio_path = input("Audio file ka path daalein: ")
audio, sr = load_audio(audio_path)

# silence removal
clean = remove_silence(audio, sr, threshold=0.001)

# clean audio save (dynamic naam)
clean_path = renaming(audio_path)
sf.write(clean_path, clean, sr)

# whisper model load
model = whisper.load_model("small")

# transcription
result = transcribe_audio(model, clean_path)

# srt generation (dynamic naam)
srt_name = f"subtitles_{os.path.splitext(os.path.basename(audio_path))[0]}.srt"
make_srt(result, srt_name)

print("Done!")