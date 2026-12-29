#!/usr/bin/env python3
"""Text to Speech of Emdalex Studio (ADR 109): puts the voice model the app downloads into
studio/voice/v1/ (iOS, Core ML) or studio/voice/android-v1/ (Android, GGUF).

    tools/voice_model.py <unzipped phonon-31m-en-coreml.zip>
    tools/voice_model.py --android <folder with config.json, tokenizer.json, model.q8.gguf>

The Android files are from https://huggingface.co/gradium/phonon-31m-en at the revision in
v1/source.json; the voices are the same files as for iOS, copied from v1.

The source is a release of https://github.com/gradium-ai/xn-ptts (Phonon 31m by Gradium, the model
and the voices are Apache 2.0). Only the voices the app offers are kept (`SpeechVoice` in
Services/TextToSpeech.swift), and every file is checked against the size and SHA-256 in bundle.json.
A changed set goes into a new folder (v2), so app versions already out keep theirs.
"""
import hashlib, json, shutil, sys
from pathlib import Path

VOICES = ["Zoey", "Harper", "Everly", "Easton", "Miles", "Russell", "Maeve", "Freya", "Hugh", "Toby",
          "Fairy Godmother", "Captain Silas Blackwater", "Master Aldric", "Grub the Ogre"]
TARGET = Path(__file__).resolve().parent.parent / "studio" / "voice" / "v1"


def android(source):
    target = TARGET.with_name("android-v1")
    if target.exists():
        sys.exit(f"{target} is there already")
    paths = {name: source / name for name in ("config.json", "tokenizer.json", "model.q8.gguf")}
    paths |= {f"voices/{name}.safetensors": TARGET / "voices" / f"{name}.safetensors" for name in sorted(VOICES)}
    files = []
    for path, origin in paths.items():
        data = origin.read_bytes()
        (target / path).parent.mkdir(parents=True, exist_ok=True)
        (target / path).write_bytes(data)
        files.append({"path": path, "size": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    (target / "bundle.json").write_text(json.dumps({"files": files}, indent=1))
    shutil.copy(TARGET / "LICENSE", target / "LICENSE")
    notice = (TARGET / "NOTICE.txt").read_text()
    (target / "NOTICE.txt").write_text(notice.replace(
        "Core ML export from https://github.com/gradium-ai/xn-ptts (v0.10.2). Changed: only some of the\nvoices are kept.",
        "8-bit GGUF weights, not changed;\nonly some of the voices are kept."))
    print(len(files), "files,", round(sum(f["size"] for f in files) / 1e6, 1), "MB")


if sys.argv[1] == "--android":
    android(Path(sys.argv[2]))
    sys.exit()

source = Path(sys.argv[1])
bundle = json.loads((source / "bundle.json").read_text())
missing = set(VOICES) - set(bundle["voices"])
if missing:
    sys.exit(f"No such voices: {sorted(missing)}")
bundle["voices"] = sorted(VOICES)
bundle["files"] = [f for f in bundle["files"]
                   if not f["path"].startswith("voices/") or Path(f["path"]).stem in VOICES]
if TARGET.exists():
    sys.exit(f"{TARGET} is there already")
for entry in bundle["files"]:
    data = (source / entry["path"]).read_bytes()
    if len(data) != entry["size"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
        sys.exit(f"{entry['path']} does not match bundle.json")
    target = TARGET / entry["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
(TARGET / "bundle.json").write_text(json.dumps(bundle, indent=1))
shutil.copy(source / "source.json", TARGET / "source.json") if not (TARGET / "source.json").exists() else None
print(len(bundle["files"]), "files,", round(sum(f["size"] for f in bundle["files"]) / 1e6, 1), "MB")
