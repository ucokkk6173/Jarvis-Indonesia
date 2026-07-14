from core.speaker import speak
from modules.browser import open_google, open_youtube, search_google
from modules.utils import get_time, get_date
from core.wakeword import detect_wake_word

def execute(text):
    text = text.lower()

    print(f"DEBUG TEXT: {text}")

    # Cek wake word
    if not detect_wake_word(text):
        print("DEBUG: Wake word tidak ditemukan")
        return True

    print("DEBUG: Wake word ditemukan")

    # Halo
    if "halo" in text:
        print("DEBUG: Menjalankan perintah HALO")
        speak("Halo Ucok, ada yang bisa saya bantu?")
        return True

    # Jam
    if "jam" in text:
        print("DEBUG: Menjalankan perintah JAM")
        speak(f"Sekarang jam {get_time()}")
        return True

    # Tanggal
    if "tanggal" in text:
        print("DEBUG: Menjalankan perintah TANGGAL")
        speak(f"Hari ini tanggal {get_date()}")
        return True

    # Google
    if "buka" in text and "google" in text:
        print("DEBUG: Menjalankan GOOGLE")
        speak("Membuka Google")
        open_google()
        return True

    # YouTube
    if "buka" in text and "youtube" in text:
        print("DEBUG: Menjalankan YOUTUBE")
        speak("Membuka YouTube")
        open_youtube()
        return True

    # Cari Google
    if "cari" in text:
        print("DEBUG: Menjalankan CARI")

        query = text

        for word in WAKE_WORDS:
            query = query.replace(word, "")

        query = query.replace("cari", "").strip()

        speak(f"Mencari {query}")
        search_google(query)
        return True

    # Keluar
    if "keluar" in text:
        print("DEBUG: Menjalankan KELUAR")
        speak("Sampai jumpa.")
        return False

    print("DEBUG: Perintah tidak dikenali")
    speak("Maaf, saya belum memahami perintah itu.")
    return True