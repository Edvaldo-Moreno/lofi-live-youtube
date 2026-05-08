import os
import subprocess
import random
import time

# =========================
# CONFIGURAÇÕES
# =========================

YOUTUBE_URL = "rtmp://a.rtmp.youtube.com/live2"
STREAM_KEY = os.getenv("YOUTUBE_STREAM_KEY")

IMAGE_URL = "https://images.unsplash.com/photo-1516280440614-37939bbacd81?w=1280"

MUSIC_SOURCES = [
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3"
]

# =========================
# STREAM
# =========================

def start_stream():

    if not STREAM_KEY:
        print("Erro: YOUTUBE_STREAM_KEY não configurada.")
        return

    print("Iniciando LoFi Live 24/7...")

    while True:

        music_url = random.choice(MUSIC_SOURCES)
        print(f"Tocando agora: {music_url}")

        command = [
            "ffmpeg",

            # imagem contínua
            "-re",
            "-loop", "1",
            "-framerate", "2",
            "-i", IMAGE_URL,

            # música
            "-stream_loop", "-1",
            "-i", music_url,

            # vídeo leve e estável
            "-c:v", "libx264",
            "-preset", "ultrafast",
            "-tune", "stillimage",
            "-s", "1280x720",
            "-pix_fmt", "yuv420p",

            # áudio
            "-c:a", "aac",
            "-b:a", "128k",
            "-ar", "44100",

            # estabilidade
            "-maxrate", "2500k",
            "-bufsize", "5000k",
            "-threads", "2",

            # saída live
            "-f", "flv",
            f"{YOUTUBE_URL}/{STREAM_KEY}"
        ]

        try:
            subprocess.run(command, check=True)

        except subprocess.CalledProcessError as e:
            print(f"Erro no FFmpeg: {e}")
            print("Reiniciando em 3 segundos...")
            time.sleep(3)

        except KeyboardInterrupt:
            print("Live encerrada manualmente.")
            break


# =========================
# START
# =========================

if __name__ == "__main__":
    start_stream()
