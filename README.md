# Speech-to-Text with Silence Removal

A Python-based Speech-to-Text pipeline that removes silence from audio, transcribes it using OpenAI Whisper, and generates SRT subtitle files.

## Features

- Audio loading (`soundfile`)
- Silence removal (RMS-based, optimized for AI-generated voices)
- Whisper transcription (English)
- Word-level timestamps
- SRT subtitle generation
- Dynamic file naming (no overlap)
- Modular code (split into functions)

## Technologies

- Python
- OpenAI Whisper
- soundfile
- numpy

## How to Run

1. Install dependencies:

```bash
pip install openai-whisper soundfile numpy
```

2. Run the script:

```bash
python main.py
```

3. Enter the audio file path when prompted (e.g., `D:\audio\1.wav`)

## Output

- `clean_<name>.wav` — audio with silence removed
- `subtitles_<name>.srt` — subtitle file

## Project Structure

```
main.py          # Main script
README.md        # Documentation
```

## What I Learned

- Audio preprocessing (RMS, silence detection)
- Whisper ASR integration
- SRT format generation
- Modular code design
- Dynamic file naming

## Future Improvements

- Process multiple audio files at once
- Support for other languages
- Compare with the `medium` model

## Author

Priyatam Kumar
