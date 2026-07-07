# TS-to-MP4-Downloader

TS-to-MP4-Downloader downloads a list of `.ts` video segment URLs, stores them temporarily, and merges them into one `.mp4` file with FFmpeg.

## Features

- Concurrent segment downloads with retry handling
- Resume-friendly behavior for existing segment files
- FFmpeg concat workflow without video re-encoding
- Temporary file cleanup after a successful merge
- Basic handling for fake `.jpeg` segment extensions

## Requirements

- Python 3.9 or newer
- FFmpeg installed and available as `ffmpeg` in your PATH
- Python packages listed in `requirements.txt`

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Check that FFmpeg is available:

```bash
ffmpeg -version
```

## Basic Usage

```python
from ts_downloader import Downloader

urls = [
    "https://example.com/video/segment000001.ts",
    "https://example.com/video/segment000002.ts",
    "https://example.com/video/segment000003.ts",
]

downloader = Downloader()
downloader.get_video(urls, "./downloads", "sample_video")
```

This creates:

```text
./downloads/sample_video.mp4
```

A runnable example is available at:

```text
examples/example.py
```

## API

### `Downloader().get_video(urls, output_folder, filename)`

Downloads all URLs, concatenates the downloaded `.ts` files, and writes the final MP4.

- `urls`: list of `.ts` segment URLs in playback order
- `output_folder`: folder where the final `.mp4` file will be saved
- `filename`: output filename without `.mp4`

Example:

```python
Downloader().get_video(urls, "./downloads", "my_video")
```

## Output And Temporary Files

The final video is saved as:

```text
{output_folder}/{filename}.mp4
```

Temporary segments are saved under:

```text
./temp_download/{safe_filename}/
```

After FFmpeg succeeds, the temporary folder is removed automatically. If FFmpeg fails, temporary files are kept so the download can be inspected or resumed.

## Practical Notes

- The script expects direct segment URLs. It does not parse `.m3u8` playlists by itself.
- The output file must not already exist. If it exists, the downloader raises `FileExistsError` before downloading.
- SSL verification is disabled by default in the current implementation.
- Segment files smaller than 1 KB are treated as incomplete and downloaded again.
- FFmpeg uses stream copy, so the merge is usually fast and does not re-encode video.

## Troubleshooting

### `ffmpeg` is not recognized

Install FFmpeg and add it to your PATH, then confirm with:

```bash
ffmpeg -version
```

### Download fails after retries

Check that each URL is reachable, not expired, and can be downloaded directly. Some sites require cookies, headers, or signed URLs.

### Output file already exists

Rename or remove the existing `.mp4` file before running the downloader again.
