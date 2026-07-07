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

    downloader = Downloader()
    downloader.get_video(urls, output_folder, filename)


if __name__ == "__main__":
    main()
