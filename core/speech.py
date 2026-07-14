from faster_whisper import WhisperModel
import sounddevice as sd
from scipy.io.wavfile import write

print("A. Sebelum load model")

# Load model sekali saat program dimulai
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("B. Model berhasil dimuat")


def listen():
    print("🎤 Mendengarkan...")

    fs = 16000
    duration = 6

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write("recordings/input.wav", fs, recording)

    segments, info = model.transcribe(
        "recordings/input.wav",
        language="id",
        beam_size=5,
        vad_filter=True
    )

    text = ""

    for segment in segments:
        text += segment.text

    text = text.strip()

    print(f"📝 {text}")

    return text.lower()