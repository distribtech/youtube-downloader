#!/usr/bin/env python3
"""
Educational YouTube Downloader using yt-dlp
For learning purposes only.
"""

import sys
import yt_dlp
from yt_dlp.utils import DownloadError

def list_formats(url: str):
    """Show all available formats (like your old manual parser, but much better)"""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

        print(f"\nTitle: {info.get('title', 'Unknown')}")
        print(f"Uploader: {info.get('uploader', 'Unknown')}")
        print(f"Duration: {info.get('duration', 0)//60} min {info.get('duration', 0)%60} sec\n")

        print("Available formats:")
        print("-" * 100)
        print(f"{'ID':<12} {'EXT':<6} {'RESOLUTION':<12} {'FPS':<4} {'FILESIZE':<10} {'VCODEC':<12} {'ACODEC':<12} {'NOTE'}")
        print("-" * 100)

        formats = info.get('formats', [])
        for f in formats:
            if f.get('vcodec') == 'none' and f.get('acodec') == 'none':
                continue  # skip useless entries

            format_id = f.get('format_id', '')
            ext = f.get('ext', '')
            res = f.get('resolution') or f"{f.get('height', '?')}p"
            fps = f.get('fps') or ''
            size = f"{f.get('filesize_approx', 0) / (1024*1024):.1f} MB" if f.get('filesize_approx') else '?'
            vcodec = f.get('vcodec', 'none')[:11]
            acodec = f.get('acodec', 'none')[:11]
            note = f.get('format_note', '')

            print(f"{format_id:<12} {ext:<6} {res:<12} {fps:<4} {size:<10} {vcodec:<12} {acodec:<12} {note}")


def download_video(url: str, format_selector: str = "bestvideo+bestaudio/best"):
    """Download with chosen format"""
    ydl_opts = {
        'format': format_selector,
        'merge_output_format': 'mp4',      # or 'mkv' if you prefer
        'outtmpl': '%(title)s [%(id)s].%(ext)s',
        'progress_hooks': [lambda d: print(f"Downloading... {d.get('_percent_str', '')} {d.get('_speed_str', '')}") if d['status'] == 'downloading' else None],
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\nStarting download with format: {format_selector}")
            ydl.download([url])
            print("\nDownload completed!")
    except DownloadError as e:
        print(f"\nDownload error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    print("=== yt-dlp Educational YouTube Downloader ===\n")

    url = input("Enter YouTube URL: ").strip()
    if not url:
        url = "https://youtu.be/C8jD0ZsP2a8"  # your test video

    # First, show formats (learning + selection)
    list_formats(url)

    print("\n" + "="*80)
    print("Examples of format selectors you can use:")
    print("  bestvideo+bestaudio/best     → Highest quality (recommended)")
    print("  bestvideo[height<=1080]+bestaudio/best[height<=1080] → Max 1080p")
    print("  bestaudio                    → Audio only (best quality)")
    print("  251+140                      → Specific itag numbers (e.g. from the list)")
    print("  bv*[ext=mp4]+ba[ext=m4a]/b   → Best mp4 compatible")
    print("="*80)

    selector = input("\nEnter format selector (or press Enter for best quality): ").strip()

    if not selector:
        selector = "bestvideo+bestaudio/best"

    download_video(url, selector)