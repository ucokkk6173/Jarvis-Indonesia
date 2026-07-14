import asyncio
import edge_tts
import pygame
import os

VOICE = "id-ID-GadisNeural"

async def _speak(text):
    filename = "recordings/voice.mp3"

    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)

    pygame.mixer.quit()

    if os.path.exists(filename):
        os.remove(filename)

def speak(text):
    asyncio.run(_speak(text))