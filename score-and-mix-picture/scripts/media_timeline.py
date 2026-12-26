"""Select the first real video track and align cuts and mix to its first frame."""
from __future__ import annotations

import json
import math
import subprocess
from fractions import Fraction
from pathlib import Path


def number(value, default=None):
    try:
        result = float(value)
        return result if math.isfinite(result) else default
    except (TypeError, ValueError):
        return default


def videos(data):
    return [s for s in data.get("streams", []) if s.get("codec_type") == "video"
            and not s.get("disposition", {}).get("attached_pic")]


def picture_span(data: dict, path: Path | None = None, *, verify=False) -> dict:
    tracks = videos(data)
    if not tracks:
        raise ValueError("Picture must contain a video stream (cover art is not video).")
    stream = tracks[0]
    index = stream.get("index", 0)
    start = number(stream.get("start_time"), 0.0)
    duration = number(stream.get("duration"))
    if stream.get("duration_ts") and stream.get("time_base"):
        duration = float(int(stream["duration_ts"]) * Fraction(stream["time_base"]))
    if (not duration or verify) and path:
        # Packet presentation order may differ from decode order with B frames.
        proc = subprocess.run([
            "ffprobe", "-v", "error", "-select_streams", str(index),
            "-show_entries", "packet=pts_time,duration_time", "-of", "json", str(path)
        ], check=True, capture_output=True, encoding="utf8")
        timestamps = [(number(p.get("pts_time")), number(p.get("duration_time"), 0))
                      for p in json.loads(proc.stdout).get("packets", [])]
        valid = [(pts, span) for pts, span in timestamps if pts is not None]
        if valid and max(valid)[1] > 0:
            start = min(valid)[0]
            duration = max(pts + span for pts, span in valid) - start
    if not duration or duration <= 0:
        raise ValueError("Video duration unavailable. Inspect the selected track before rendering.")
    return {"stream_index": index, "start": start, "end": start + duration, "duration": duration}
