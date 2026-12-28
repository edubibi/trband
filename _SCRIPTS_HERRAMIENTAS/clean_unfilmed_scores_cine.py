# -*- coding: utf-8 -*-
"""Clean metadata, apply Eduardo Ramirez / Khem Aura Records tags + musicians +
'Inspired by' credits, and preserve 1/12..12/12 order without numbered filenames."""

import hashlib
import io
import os
import re
import struct
import sys
import mutagen
from mutagen.id3 import ID3, APIC, COMM, TALB, TCOM, TCOP, TCON, TDRC, TIT2, TPE1, TPE2, TPUB, TRCK
from mutagen.wave import WAVE
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

MP3_DIR = r"C:\Users\Usuario\Desktop\AUDACITy MIX\CINE"
WAV_DIR = r"C:\Users\Usuario\Desktop\AUDACITy MIX\CINE\DISCO wav"
COVER_SRC = r"C:\Users\Usuario\Desktop\AUDACITy MIX\CINE\portada_unfilmed_scores.jpg"

ALBUM = "Unfilmed Scores"
ARTIST = "The Research Band"
COMPOSER = "Eduardo Ramírez de Cartagena"
YEAR = "2027"
GENRE = "Film Score / Soundtrack"
PUBLISHER = "Khem Aura Records"
COPYRIGHT = "© 2027 Khem Aura Records / Eduardo Ramírez de Cartagena"
MUSICIANS_LINE = (
    "Músicos: Eduardo R. de Cartagena, Nara Blue, Luca A. Fiammetti, "
    "Erik Solberg Andrade, Alba Cisneros Montalbán, Hiroshi Tanaka"
)

# Canonical title, track number (1/12..12/12), and film inspiration
TRACK_ORDER = [
    ("Its Possible", "1/12", "Ocean's Eleven"),
    ("Red Carpet Show", "2/12", "Arthur"),
    ("Crystal Radio", "3/12", "La La Land"),
    ("North Side East Time", "4/12", "En la órbita de Beverly Hills Cop / Buddy Movie policial"),
    ("The Light She Leaves Behind", "5/12", "Notting Hill"),
    ("My Soul Will Fly to You", "6/12", "Titanic"),
    ("Futur City", "7/12", "Blade Runner"),
    ("Weooo", "8/12", "Heat (1995)"),
    ("More and More", "9/12", "Superdetective en Hollywood (Beverly Hills Cop)"),
    ("Chips on the Table Green", "10/12", "House of Cards"),
    ("Behind the Glass", "11/12", "Casino Royale"),
    ("We Don't Need Another Hero", "12/12", "Mad Max"),
]
TITLE_MAP = {title.lower(): (title, trck, insp) for title, trck, insp in TRACK_ORDER}


def strip_leading_number(stem: str) -> tuple[str, str, str]:
    """Normalize title, remove leading number, and look up track order & inspiration."""
    cleaned = re.sub(r"^\d+[\s._-]*", "", stem).strip()
    key = cleaned.lower()
    if key in TITLE_MAP:
        return TITLE_MAP[key]
    return cleaned, "", ""


def build_comment(inspired_in: str) -> str:
    parts = []
    if inspired_in:
        parts.append(f"Inspirado en: {inspired_in}")
    parts.append(MUSICIANS_LINE)
    parts.append("SGAE Socio Nº 29.751 · Khem Aura Records © 2027")
    return " | ".join(parts)


def load_cover_jpeg_bytes(max_size: int = 1000) -> bytes | None:
    """Load and resize cover art for compact ID3 APIC embedding."""
    if not os.path.exists(COVER_SRC):
        return None
    with Image.open(COVER_SRC) as img:
        rgb = img.convert("RGB")
        rgb.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=90, optimize=True)
        return buf.getvalue()


def populate_id3(id3: ID3, title: str, track_num: str, inspired_in: str, cover_bytes: bytes | None = None) -> ID3:
    """Populate clean ID3v2.3 tags keeping track number order without numbering titles."""
    id3.add(TIT2(encoding=3, text=title))
    id3.add(TPE1(encoding=3, text=ARTIST))
    id3.add(TPE2(encoding=3, text=ARTIST))
    id3.add(TALB(encoding=3, text=ALBUM))
    id3.add(TCOM(encoding=3, text=COMPOSER))
    id3.add(TDRC(encoding=3, text=YEAR))
    if track_num:
        id3.add(TRCK(encoding=3, text=track_num))
    id3.add(TCON(encoding=3, text=GENRE))
    id3.add(TPUB(encoding=3, text=PUBLISHER))
    id3.add(TCOP(encoding=3, text=COPYRIGHT))
    id3.add(COMM(encoding=3, lang="spa", desc="", text=build_comment(inspired_in)))
    if cover_bytes:
        id3.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=cover_bytes))
    return id3


def _pad_even(data: bytes) -> bytes:
    return data + (b"\x00" if len(data) % 2 else b"")


def build_riff_info_chunk(title: str, track_num: str, inspired_in: str) -> bytes:
    """Build a valid RIFF LIST/INFO metadata chunk using safe cp1252 bytes."""
    trck_short = track_num.split("/")[0] if track_num else ""
    pairs = [
        (b"INAM", title),
        (b"IART", ARTIST),
        (b"IPRD", ALBUM),
        (b"ICRD", YEAR),
        (b"IGNR", GENRE),
    ]
    if trck_short:
        pairs.append((b"ITRK", trck_short))
    pairs.extend([
        (b"ICOP", "(c) 2027 Khem Aura Records / Eduardo Ramirez de Cartagena"),
        (b"ICMT", build_comment(inspired_in).replace("©", "(c)")),
    ])
    subchunks = bytearray(b"INFO")
    for tag, val in pairs:
        raw = val.encode("cp1252", errors="replace") + b"\x00"
        subchunks += tag + struct.pack("<I", len(raw)) + _pad_even(raw)
    return b"LIST" + struct.pack("<I", len(subchunks)) + _pad_even(bytes(subchunks))


def rewrite_wav_clean(wav_path: str, title: str, track_num: str, inspired_in: str) -> tuple[str, str]:
    """Rewrite RIFF chunks preserving exact audio payload, then attach fresh ID3v2.3."""
    data_hash_before = None
    kept_chunks = []

    with open(wav_path, "rb") as fp:
        header = fp.read(12)
        if header[:4] != b"RIFF" or header[8:12] != b"WAVE":
            raise ValueError(f"No es WAV RIFF valido: {wav_path}")
        file_size = os.path.getsize(wav_path)
        pos = 12
        while pos + 8 <= file_size:
            fp.seek(pos)
            cid = fp.read(4)
            csz = struct.unpack("<I", fp.read(4))[0]
            payload = fp.read(csz)
            pos += 8 + csz + (csz % 2)
            if cid == b"data":
                data_hash_before = hashlib.sha256(payload).hexdigest()
            if cid in (b"id3 ", b"ID3 "):
                continue
            if cid == b"LIST" and payload[:4] == b"INFO":
                continue
            kept_chunks.append((cid, payload))

    info_chunk = build_riff_info_chunk(title, track_num, inspired_in)
    body = bytearray(b"WAVE")
    for cid, payload in kept_chunks:
        body += cid + struct.pack("<I", len(payload)) + _pad_even(payload)
    body += info_chunk

    tmp_path = wav_path + ".tmp"
    with open(tmp_path, "wb") as fp:
        fp.write(b"RIFF")
        fp.write(struct.pack("<I", len(body)))
        fp.write(body)
    os.replace(tmp_path, wav_path)

    wav = WAVE(wav_path)
    if wav.tags is None:
        wav.add_tags()
    else:
        wav.tags.clear()
    populate_id3(wav.tags, title, track_num, inspired_in, cover_bytes=None)
    wav.save(v2_version=3)

    data_hash_after = None
    with open(wav_path, "rb") as fp:
        file_size = os.path.getsize(wav_path)
        pos = 12
        while pos + 8 <= file_size:
            fp.seek(pos)
            cid = fp.read(4)
            csz = struct.unpack("<I", fp.read(4))[0]
            if cid == b"data":
                data_hash_after = hashlib.sha256(fp.read(csz)).hexdigest()
                break
            pos += 8 + csz + (csz % 2)

    if data_hash_before != data_hash_after:
        raise RuntimeError(f"Audio hash mismatch on {wav_path}")
    return data_hash_before, data_hash_after


def process_folder(folder: str, ext: str, cover_bytes: bytes | None) -> None:
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith(ext))
    for fname in files:
        old_path = os.path.join(folder, fname)
        stem = os.path.splitext(fname)[0]
        clean_title, track_num, inspired_in = strip_leading_number(stem)
        new_fname = f"{clean_title}{ext}"
        new_path = os.path.join(folder, new_fname)

        if old_path != new_path:
            if old_path.lower() != new_path.lower() and os.path.exists(new_path):
                raise FileExistsError(f"Destino ya existe: {new_path}")
            os.rename(old_path, new_path)

        if ext == ".mp3":
            try:
                ID3(new_path).delete()
            except Exception:
                pass
            populate_id3(ID3(), clean_title, track_num, inspired_in, cover_bytes=cover_bytes).save(new_path, v2_version=3)
            check = ID3(new_path)
            print(f"[MP3] #{check.get('TRCK')} | {new_fname} | TIT2={check['TIT2']} | COMM={check.get('COMM::spa')}")
        else:
            h_before, h_after = rewrite_wav_clean(new_path, clean_title, track_num, inspired_in)
            check = mutagen.File(new_path)
            print(f"[WAV] #{check.tags.get('TRCK')} | {new_fname} | TIT2={check.tags['TIT2']} | AUDIO_SHA256_OK={h_before == h_after}")


def main() -> None:
    cover_bytes = load_cover_jpeg_bytes(1000)
    print(f"Cover bytes para MP3: {len(cover_bytes) if cover_bytes else 0}")
    print("\n--- PROCESANDO MP3 ---")
    process_folder(MP3_DIR, ".mp3", cover_bytes)
    print("\n--- PROCESANDO WAV ---")
    process_folder(WAV_DIR, ".wav", None)


if __name__ == "__main__":
    main()
