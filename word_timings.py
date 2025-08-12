from faster_whisper import WhisperModel
import csv, json, sys, re, os

def print_usage():
    print(f"Usage: {os.path.basename(sys.argv[0])} <source_wav>")
    print("Example: python word_timings.py")

if len(sys.argv) < 2:
    print_usage()
    sys.exit(1)

# In your transcription loop (Faster-Whisper):
def hms(t):
    m, s = divmod(float(t), 60)
    return f"{int(m):02d}:{s:06.3f}"

audio = sys.argv[1]
json_path = os.path.splitext(audio)[0] + ".json"

model = WhisperModel("base", device="cpu")  # use "cuda" if you have a GPU
segments, _ = model.transcribe(audio, word_timestamps=True)

rows = []
for seg in segments:
    for w in seg.words or []:
        rows.append({
            "word": w.word.strip(),
            "start_sec": round(w.start or seg.start, 3),
            "end_sec": round(w.end or seg.end, 3)
        })

with open(json_path, "w") as f:
    json.dump(rows, f, indent=2)


print(f"Saved {len(rows)} words to {json_path}")
