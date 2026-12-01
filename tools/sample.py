#!/usr/bin/env python3
"""Emdalex Studio sample video: turns a video's folder from the iPhone into the package the app
downloads into an account's empty Videos (studio/sample/sample.json + files; iOS `SampleVideo`).

Make the video in the app (clips, cover, sound, Create Video), then copy the app's videos off the
phone connected by cable (any folder; the video's folder is the one whose project.json has the
right "name"):
  xcrun devicectl list devices
  xcrun devicectl device copy from --device <UDID> --domain-type appDataContainer \
      --domain-identifier com.emdalex.studio --source "Library/Application Support/Projects" \
      --destination ~/Desktop/Projects
The folder must hold assembled.mp4 made after the last change.

Usage (from the site repo root):  python3 tools/sample.py <video folder> [--keep]
By default the videos are made smaller with ffmpeg (brew install ffmpeg): each clip is cut to
the part the video uses and every video becomes HEVC (clips ~4 Mbit/s, the created video
~3.5 Mbit/s), same size and frame rate. --keep copies the files as they are.
Replaces studio/sample/ entirely. Only our own footage or CC0 / public domain (as the gallery).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "studio" / "sample"
SKIP = {"project.json", "assembled-new.mp4", ".DS_Store",
        # Keys of the clips as they are on the phone (the compressed clips differ: "Updated"),
        # and the old Edit Video mark (ADR 55)
        "assembled.edited", "assembled-clips.key", "assembled-picture.key", "assembled-edit.key",
        "assembled-result.created"}
RESULT_KEY = "assembled-result.key"
EDIT = "assembled-edit.json"
SAFE = re.compile(r"^[A-Za-z0-9._-]+$")
MAX_TOTAL = 60 * 1024 * 1024   # the app downloads it on any network: keep it small
VIDEO_EXT = {".mov", ".mp4", ".m4v"}
CLIP_BITRATE = "4M"
EXPORT_BITRATE = "3500k"


def safe_name(name: str) -> str:
    stem, dot, ext = name.rpartition(".")
    stem = re.sub(r"[^A-Za-z0-9_-]+", "-", stem if dot else name).strip("-") or "file"
    return f"{stem}.{ext}" if dot else stem


def swift_json(value) -> str:
    """JSON as the app's JSONEncoder with .sortedKeys writes it: no spaces, whole doubles
    without ".0", "/" escaped."""
    if isinstance(value, dict):
        return "{" + ",".join(f"{swift_json(k)}:{swift_json(value[k])}" for k in sorted(value)) + "}"
    if isinstance(value, list):
        return "[" + ",".join(swift_json(v) for v in value) + "]"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, (int, float)):
        return repr(value)
    return json.dumps(value, ensure_ascii=False).replace("/", "\\/")


def result_key(project: dict) -> str:
    """`assembled-result.key` of a video without Edit Video edits (iOS `VideoEditStore.resultKey`):
    without it the app counts the video's music as newer than the created video — In progress,
    Edit Video "Edited", no SHARE ON YouTube (2026-12-01)."""
    sound = project.get("sound") or {}
    music = sound.get("music")
    key = {"edit": {"ducksUnderVoice": True, "holds": [], "texts": [], "voiceVolume": 1, "voices": []},
           "clipsVolume": sound.get("clipsVolume", 0.5),
           "musicVolume": sound.get("musicVolume", 0.5) if music else 0}
    if music:
        key["music"] = {k: music[k] for k in ("duration", "fadesIn", "fadesOut", "fileName", "id", "loops", "title")
                        if k in music}
    return swift_json(key)


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], check=True, capture_output=True, text=True)
    return float(out.stdout.strip())


def encode(src: Path, dst: Path, bitrate: str, start: float = 0, end: float | None = None) -> None:
    """HEVC (hvc1, plays everywhere on Apple devices), audio AAC; frame-accurate cut."""
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src)]
    if start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    if end is not None:
        cmd += ["-to", f"{end:.3f}"]
    cmd += ["-map", "0:v:0", "-map", "0:a?", "-c:v", "hevc_videotoolbox", "-b:v", bitrate,
            "-tag:v", "hvc1", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)


def compress(src: Path, project: dict, work: Path) -> dict[str, Path]:
    """Smaller copies of the clips (cut to what the video uses; keptRanges moved to match) and of
    the created video. Returns {relative path: file to publish instead of the original}."""
    replaced: dict[str, Path] = {}
    clips_by_file: dict[str, list[dict]] = {}
    for clip in project.get("clips", []):
        clips_by_file.setdefault(clip["fileName"], []).append(clip)
    for file_name, clips in clips_by_file.items():
        source = src / file_name
        if source.suffix.lower() not in VIDEO_EXT or not source.exists():
            continue
        whole = duration(source)
        # The part of the file any clip uses (a file shared by clips after Replace keeps all)
        spans = []
        for clip in clips:
            ranges = clip.get("keptRanges") or [{"start": 0, "end": whole}]
            spans += [(r["start"], r["end"]) for r in ranges]
        start = max(0.0, min(s for s, _ in spans))
        end = min(whole, max(e for _, e in spans))
        target = work / file_name
        encode(source, target, CLIP_BITRATE, start, end if end < whole - 0.05 else None)
        new_length = duration(target)
        for clip in clips:
            if start > 0 or clip.get("keptRanges"):
                ranges = clip.get("keptRanges") or [{"start": 0, "end": whole}]
                clip["keptRanges"] = [{"start": max(0, r["start"] - start),
                                       "end": min(new_length, r["end"] - start)} for r in ranges]
            clip["fileDuration"] = new_length
        replaced[file_name] = target
        print(f"  {file_name}: {source.stat().st_size / 1e6:.1f} → {target.stat().st_size / 1e6:.1f} MB")
    export = src / "assembled.mp4"
    target = work / "assembled.mp4"
    encode(export, target, EXPORT_BITRATE)
    replaced["assembled.mp4"] = target
    print(f"  assembled.mp4: {export.stat().st_size / 1e6:.1f} → {target.stat().st_size / 1e6:.1f} MB")
    return replaced


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    keep = "--keep" in sys.argv[1:]
    if len(args) != 1:
        sys.exit(__doc__)
    src = Path(args[0]).expanduser().resolve()
    project = json.loads((src / "project.json").read_text())
    if not (src / "assembled.mp4").exists():
        sys.exit("No assembled.mp4: tap Create Video in the app first.")

    # This phone's own fields: the app sets the owner, YouTube uploads and streams stay behind
    for key in ("owner", "youTube", "scheduledStreams", "scheduledStream"):
        project.pop(key, None)

    # Sound files may carry the picked file's name: URL-safe names, project.json follows
    renames = {}
    sound = project.get("sound") or {}
    tracks = ([sound["music"]] if sound.get("music") else []) + sound.get("voices", [])
    for track in tracks:
        old = track["fileName"]
        if not SAFE.match(old):
            new = safe_name(old)
            renames[f"Sound/{old}"] = f"Sound/{new}"
            track["fileName"] = new

    with tempfile.TemporaryDirectory() as tmp:
        replaced = {} if keep else compress(src, project, Path(tmp))
        files = []
        for path in sorted(p for p in src.rglob("*") if p.is_file() and p.name not in SKIP):
            rel = path.relative_to(src).as_posix()
            path = replaced.get(rel, path)
            rel = renames.get(rel, rel)
            if not all(SAFE.match(part) for part in rel.split("/")):
                sys.exit(f"Not a URL-safe path: {rel}")
            files.append((path, rel))

        # The created video is current: the app must not show the sample as In progress
        if (src / EDIT).exists():
            if renames or not (src / RESULT_KEY).exists():
                sys.exit("Edit Video edits: tap Create Video in the app, and keep the music file's name URL-safe.")
        else:
            files = [(p, r) for p, r in files if r != RESULT_KEY]
            key_file = Path(tmp) / RESULT_KEY
            key_file.write_text(result_key(project))
            files.append((key_file, RESULT_KEY))

        total = sum(p.stat().st_size for p, _ in files)
        if total > MAX_TOTAL:
            sys.exit(f"{total / 1e6:.1f} MB is too big (limit {MAX_TOTAL / 1e6:.0f} MB): shorter clips or 720p.")

        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir(parents=True)
        for path, rel in files:
            target = OUT / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
        manifest = {
            "version": 1,
            "project": project,
            "files": [{"path": rel, "bytes": path.stat().st_size} for path, rel in files],
        }
    (OUT / "sample.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    print(f"studio/sample/: \"{project['name']}\", {len(project.get('clips', []))} clips, "
          f"{len(files)} files, {total / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
