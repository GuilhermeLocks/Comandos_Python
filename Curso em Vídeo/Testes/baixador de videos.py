
import yt_dlp
from pathlib import Path

url = input("Digite a URL para extrair o MP3: ").strip()

ydl_opts = {
    # Pasta de destino
    "outtmpl": str(Path("E:/") / "%(title)s.%(ext)s"),

    # Melhor áudio disponível
    "format": "bestaudio/best",

    # Cookies do Firefox
    "cookiesfrombrowser": ("firefox",),

    # Runtime JavaScript e resolução de desafios do YouTube
    "js_runtimes": {
        "deno": {}
    },
    "remote_components": ["ejs:github"],

    # Conversão para MP3 em 192 kbps
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],

    # Não baixar playlists inteiras
    "noplaylist": True,
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("\nDownload e conversão concluídos!")

except Exception as erro:
    print(f"\nNão foi possível baixar o áudio:\n{erro}")

input("\nPressione Enter para sair...")
# https://www.youtube.com/watch?v=rY0WxgSXdEE
