print("1. Main dimulai")

from core.speech import listen
print("2. Speech berhasil diimport")

from core.command_engine import execute
print("3. Command engine berhasil diimport")

while True:
    print("4. Masuk loop")

    text = listen()
    print("5. Listen selesai:", text)

    if not text:
        continue

    if not execute(text):
        break