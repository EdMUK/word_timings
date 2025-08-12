
# word_timings

A simple Python script to extract word-level timing information from audio files using the [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) speech-to-text model. Ideal for games and applications requiring on screen audio captions.

## Features
- Transcribes audio files (WAV) and outputs word-level start/end times.
- Outputs results as a JSON file alongside the input audio.
- Uses the efficient Faster-Whisper model for fast and accurate transcription.

## Installation

1. **Clone this repository:**
	```sh
	git clone https://github.com/EdMUK/word_timings.git
	cd word_timings
	```
2. **Install dependencies:**
	```sh
	pip install faster-whisper
	```
	(You may also need to install additional dependencies for audio processing, e.g. ffmpeg.)

## Usage

```sh
python3 word_timings.py <source_wav>
```

Example:
```sh
python3 word_timings.py ../pusher/assets/story/audio/en_tom_intro.wav
```

This will create a JSON file (e.g. `en_tom_intro.json`) with an array of word objects, each containing:
- `word`: The recognized word
- `start_sec`: Start time in seconds
- `end_sec`: End time in seconds

## Output Example
```json
[
  { "word": "Hello", "start_sec": 0.12, "end_sec": 0.45 },
  { "word": "world", "start_sec": 0.46, "end_sec": 0.80 }
]
```

## License

MIT License

Copyright (c) 2025 Unabated Games Ltd

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
