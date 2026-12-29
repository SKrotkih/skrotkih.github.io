#!/usr/bin/env python3
"""Text to Speech of Emdalex Studio (ADR 109): puts the voice model the app downloads into
studio/voice/v1/.

    tools/voice_model.py <unzipped phonon-31m-en-coreml.zip>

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
