from core.speech import listen
from core.command_engine import is_wake_word

while True:
    text = listen()

    if not text:
        continue

    if is_wake_word(text):
        print("✅ Wake word terdeteksi!")
        # Nanti lanjut execute_command(text)
    else:
        print("❌ Bukan perintah untuk Jarvis")