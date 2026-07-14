from core.speaker import speak
from core.wakeword import detect_wake_word

from modules.browser import (
    open_google,
    open_youtube,
    search_google
)

from modules.utils import (
    get_time,
    get_date
)


def execute(text):
    text = text.lower()

    print(f"DEBUG: {text}")

    if not detect_wake_word(text):
        return True

    if "halo" in text:
        speak("Halo Ucok, ada yang bisa saya bantu?")
        return True

    if "jam" in text:
        speak(f"Sekarang jam {get_time()}")
        return True

    if "tanggal" in text:
        speak(f"Hari ini tanggal {get_date()}")
        return True

    if "buka" in text and "google" in text:
        speak("Membuka Google")
        open_google()
        return True

    if "buka" in text and "youtube" in text:
        speak("Membuka YouTube")
        open_youtube()
        return True

    if "cari" in text:
        query = text

        query = query.replace("jarvis", "")
        query = query.replace("cari", "").strip()

        speak(f"Mencari {query}")
        search_google(query)
        return True

    if "keluar" in text:
        speak("Sampai jumpa.")
        return False

    speak("Maaf, saya belum memahami perintah itu.")
    return True