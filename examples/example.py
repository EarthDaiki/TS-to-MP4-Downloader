import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from ts_downloader import Downloader


def main():
    # Replace these sample URLs with real .ts segment URLs from your source.
    urls = [
        "https://example.com/video/segment000001.ts",
        "https://example.com/video/segment000002.ts",
        "https://example.com/video/segment000003.ts",
    ]

    # The downloader writes the final MP4 to this folder.
    output_folder = "./downloads"

    # The final file will be saved as ./downloads/sample_video.mp4.
    filename = "sample_video"

    # Add any HTTP headers required by the source server.
    # Common examples are User-Agent, Referer, Cookie, or Authorization.
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/149.0.0.0 Safari/537.36"
        ),
        "Referer": "https://example.com/",
    }

    downloader = Downloader()
    downloader.get_video(urls, output_folder, filename, headers=headers)


if __name__ == "__main__":
    main()
