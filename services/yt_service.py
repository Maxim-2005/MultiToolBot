import os
import yt_dlp
import asyncio
from pathlib import Path

DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)

def _download_video(url: str) -> str:
    """
    Скачивает видео БЕЗ ffmpeg!
    Качаем готовый mp4 файл (видео+аудио вместе)
    """
    ydl_opts = {
        # Скачиваем ГОТОВЫЙ mp4 файл (не разделяем потоки!)
        "format": "best[ext=mp4]/bestvideo[ext=mp4]+bestaudio[ext=m4a]/best",
        "outtmpl": str(DOWNLOAD_DIR / "%(id)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        # НЕ пытаемся сливать потоки!
        "merge_output_format": "mp4",
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        
        if os.path.exists(filename):
            return filename
        
        # Фолбэк: ищем файл
        base = os.path.splitext(filename)[0]
        for ext in [".mp4", ".mkv", ".webm", ".flv"]:
            if os.path.exists(base + ext):
                return base + ext
                
        raise FileNotFoundError(f"Видеофайл не найден: {filename}")

def _download_audio(url: str) -> str:
    """
    Скачивает ТОЛЬКО аудио с YouTube БЕЗ ffmpeg!
    """
    ydl_opts = {
        "format": "bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio",
        "outtmpl": str(DOWNLOAD_DIR / "%(id)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "postprocessors": [],
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        
        if os.path.exists(filename):
            return filename
        
        base = os.path.splitext(filename)[0]
        for ext in [".m4a", ".webm", ".ogg", ".opus"]:
            if os.path.exists(base + ext):
                return base + ext
                
        raise FileNotFoundError(f"Аудиофайл не найден: {filename}")

async def download_video(url: str) -> str:
    return await asyncio.to_thread(_download_video, url)

async def download_audio(url: str) -> str:
    return await asyncio.to_thread(_download_audio, url)