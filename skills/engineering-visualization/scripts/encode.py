"""Check a Blender shot frame sequence, encode H.264 and verify the stream."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import struct
import subprocess


def preflight(folder):
    info = json.loads((folder / "shot.json").read_text(encoding="utf-8"))
    shot = info["shot"]
    count = shot["frames"]
    if type(count) is not int or count < 2 or info["frames_rendered"] != count:
        raise ValueError("Expected a completed animation render")
    if type(shot["fps"]) is not int or shot["fps"] <= 0:
        raise ValueError("Expected a positive integer fps")
    files = folder / "frames"
    if {p.name for p in files.glob("*.png")} != {f"{i:04d}.png" for i in range(1, count+1)}:
        raise ValueError("Missing or extra PNG frames")
    for i in range(1, count+1):
        with (files / f"{i:04d}.png").open("rb") as stream:
            header = stream.read(24)
        if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or (
            struct.unpack(">II", header[16:24]) != (shot["width"], shot["height"])
        ):
            raise ValueError(f"Wrong PNG dimensions or header at frame {i}")
    return shot


def verify(stream, shot):
    if (stream["codec_name"] != "h264" or stream["pix_fmt"] != "yuv420p"
            or int(stream["nb_read_frames"]) != shot["frames"]
            or Fraction(stream["avg_frame_rate"]) != shot["fps"]
            or stream["width"] != shot["width"] or stream["height"] != shot["height"]
            or abs(float(stream["duration"]) - shot["frames"]/shot["fps"]) > 0.5/shot["fps"]):
        raise ValueError("Video differs from shot settings")


def encode(folder, output):
    if output.exists() or output.suffix.lower() != ".mp4":
        raise ValueError("Supply a new MP4 file path")
    shot = preflight(folder)
    path = str(output.resolve())
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-xerror", "-framerate",
                    str(shot["fps"]), "-start_number", "1", "-i",
                    str(folder.resolve() / "frames/%04d.png"), "-frames:v", str(shot["frames"]),
                    "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-an", path], check=True)
    result = subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
        "stream=codec_name,pix_fmt,width,height,nb_read_frames,avg_frame_rate,duration", "-of", "json", path
    ], text=True)
    stream = json.loads(result)["streams"][0]
    verify(stream, shot)
    return stream


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shot_directory", type=Path)
    parser.add_argument("new_mp4", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(encode(args.shot_directory, args.new_mp4), indent=2))
    except (OSError, KeyError, IndexError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
