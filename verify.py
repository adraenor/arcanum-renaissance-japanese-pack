"""Verify the free Japanese language pack without a copy of the game."""
import hashlib
import json
from pathlib import Path
import re
import tempfile
import unicodedata
import zipfile

from build import build, check_catalogue


ROOT = Path(__file__).resolve().parent
PACK = ROOT / "pack"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify():
    manifest = json.loads((PACK / "pack.json").read_bytes())
    for key, value in dict(locale="ja", encoding="utf-8", editions=["en"],
                           modules=["Arcanum"], uap="2.0.2", hotfix="1.2.0").items():
        require(manifest[key] == value, key)
    require(tuple(map(int, manifest["minimum"].split("."))) >= (2, 8, 1),
            "This pack requires a Japanese-capable build")
    for path in (ROOT / "README.md", PACK / "notices/credits.txt"):
        notice = path.read_text("utf8")
        for term in ("原作の日本語訳：higesho", "https://higesho.github.io/arcanum-ja/",
                     "https://github.com/higesho/arcanum-ja\n", "一部の訳文を変更", "無料",
                     "https://github.com/adraenor/arcanum-modern/issues"):
            require(term in notice, f"Missing credit or condition in {path}: {term}")

    raw = (PACK / "interface.tsv").read_bytes()
    require(check_catalogue(raw) >= 1265, "Incomplete interface")
    labels = dict(line.split("\t") for line in raw.decode().splitlines())
    require(labels["en"] == "ja" and labels["Play"] == "プレイ", "Wrong language")
    pad = r"\[(?:[A-Z]+[0-9]?|Right|Down|Up|Left|Steam|DeckX|View|D-pad)\]"
    for key, value in labels.items():
        require(re.findall(pad, key) == re.findall(pad, value), key)

    counts = {".mes": 0, ".dlg": 0, ".srt": 0}
    cue_count = 0
    for p in PACK.rglob("*"):
        if not p.is_file():
            continue
        require(p.suffix in {*counts, ".tsv", ".json", ".txt"}, p)
        text = p.read_text("utf8")
        require(text and "\ufffd" not in text and "\0" not in text
                and unicodedata.is_normalized("NFC", text), p)
        if p.suffix in counts:
            counts[p.suffix] += 1
        if p.suffix == ".dlg":
            columns = 6 if re.fullmatch(r"0304[2-5].*_stone_exa\.dlg", p.name) else 7
            for line in text.splitlines():
                require(re.fullmatch(r"\{\d+\}" + r"\{[^{}]*\}" * (columns - 1), line), p)
        if p.suffix == ".srt":
            for number, block in enumerate(text.strip().split("\n\n"), 1):
                counter, timing, message = block.split("\n", 2)
                start, stop = timing.split(" --> ")
                require(int(counter) == number and start < stop and message.strip(), p)
                cue_count += 1
    require(counts == {".dlg": 714, ".mes": 94, ".srt": 51} and cue_count == 262, counts)
    require((PACK / "module/movies/02112.1.srt").exists(), "Missing second movie track")
    with tempfile.TemporaryDirectory() as directory:
        archive = build(PACK, Path(directory))
        with zipfile.ZipFile(archive) as z:
            meta = json.loads(z.read("pack.json"))
            hashes = meta.pop("files")
            require(meta == manifest and len(z.namelist()) == len(hashes) + 1, "Manifest")
            for name, digest in hashes.items():
                data = z.read(name)
                require(data == (PACK / name).read_bytes() and
                        hashlib.sha256(data).hexdigest() == digest, name)
    print(f"Verified {len(labels)} interface entries, {counts}, {cue_count} cues and all file hashes")


if __name__ == "__main__":
    verify()
