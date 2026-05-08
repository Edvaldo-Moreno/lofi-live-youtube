import os
import subprocess
import random
import time
import requests

# Configurações
YOUTUBE_URL = "rtmp://a.rtmp.youtube.com/live2"
STREAM_KEY = os.getenv("qfzv-2bqj-v64h-jd0x-1s7v")
IMAGE_URL = os.getenv("BACKGROUND_IMAGE_URL", "https://images.unsplash.com/photo-1516280440614-37939bbacd81?q=80&w=1920&auto=format&fit=crop") # Imagem padrão Lo-Fi

# Lista de URLs de música Lo-Fi (Exemplo com músicas royalty-free)
# Em um cenário real, você pode usar uma API ou um scraper para alimentar esta lista
MUSIC_SOURCES = [
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"
]

def get_random_music():
    """Retorna uma URL de música aleatória."""
    # Aqui você poderia integrar com uma API real ou uma lista maior
    return random.choice(MUSIC_SOURCES)

def start_stream():
    if not STREAM_KEY:
        print("Erro: YOUTUBE_STREAM_KEY não configurada.")
        return

    print("Iniciando stream infinita...")
    
    while True:
        music_url = get_random_music()
        print(f"Tocando agora: {music_url}")
        
        # Comando FFmpeg para fazer o stream de uma imagem estática + áudio da URL
        command = [
            'ffmpeg',
            '-re', 
            '-loop', '1',
            '-i', IMAGE_URL,
            '-i', music_url,
            '-c:v', 'libx264',
            '-preset', 'veryfast',
            '-tune', 'stillimage',
            '-pix_fmt', 'yuv420p',
            '-c:a', 'aac',
            '-b:a', '128k',
            '-shortest', 
            '-f', 'flv',
            f"{YOUTUBE_URL}/{STREAM_KEY}"
        ]
        
        try:
            # Usamos subprocess.run para que ele espere a música acabar antes de pegar a próxima
            subprocess.run(command, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Erro no FFmpeg: {e}. Reiniciando em 5 segundos...")
            time.sleep(5)

if __name__ == "__main__":
    start_stream()
