

import subprocess
from pathlib import Path


def extract_audio(video_path, output_path):
    video_path = Path(video_path)
    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    command = [
        "ffmpeg",
        "-i", str(video_path),
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-c:a", "pcm_s16le",
        "-y",
        str(output_path)
    ]

    subprocess.run(command, check=True)

    return output_path


if __name__ == "__main__":
    print("Audio extraction module is ready.")
