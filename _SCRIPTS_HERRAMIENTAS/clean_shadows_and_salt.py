import struct
import os
import wave
import mutagen
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, TIT2, TPE1, TCOM, TALB, TDRC, TRCK, TCON

disco_dir = r"C:\Users\Usuario\Desktop\AUDACITy MIX\Style KING CRIMSON thems\DISCO"
mp3_dir = os.path.join(disco_dir, "mp3 SGAE")

wav_path = os.path.join(disco_dir, "12Shadows and Salt.wav")
mp3_path = os.path.join(mp3_dir, "Shadows and Salt.mp3")

title = "Shadows and Salt"
artist = "The Research Band"
composer = "Eduardo Ramírez de Cartagena de Gabriel"
album = "The Research Band"
year = "2026"
track = "12"
genre = "Progressive Rock"

print("=== 1. COMPROBANDO ESTADO PREVIO ===")
with open(wav_path, "rb") as f:
    d_wav = f.read(50000)
print("WAV previo - Suno:", b"suno" in d_wav.lower(), "| Lavf:", b"lavf" in d_wav.lower())

with open(mp3_path, "rb") as f:
    d_mp3 = f.read(50000)
print("MP3 previo - Suno:", b"suno" in d_mp3.lower(), "| Lavf:", b"lavf" in d_mp3.lower())

# --- 2. LIMPIAR WAV ---
def clean_wav_riff(path, title_str):
    with open(path, "rb") as f:
        header = f.read(12)
        if header[:4] != b"RIFF" or header[8:12] != b"WAVE":
            raise ValueError(f"Not a valid RIFF WAVE: {path}")
        file_data = f.read()

    offset = 0
    clean_chunks = []
    while offset < len(file_data):
        if offset + 8 > len(file_data):
            break
        chunk_id = file_data[offset:offset+4]
        chunk_size = struct.unpack("<I", file_data[offset+4:offset+8])[0]
        chunk_data = file_data[offset+8:offset+8+chunk_size]
        pad = 1 if chunk_size % 2 != 0 else 0
        offset += 8 + chunk_size + pad

        if chunk_id in [b"fmt ", b"data", b"fact"]:
            clean_chunks.append((chunk_id, chunk_data))

    def make_field(fourcc, val_str):
        val = val_str.encode("utf-8") + b"\x00"
        if len(val) % 2 != 0:
            val += b"\x00"
        return fourcc + struct.pack("<I", len(val)) + val

    info_sub = (
        make_field(b"INAM", title_str) +
        make_field(b"IART", artist) +
        make_field(b"IPRD", album) +
        make_field(b"ICRD", year) +
        make_field(b"IGNR", genre)
    )
    info_payload = b"INFO" + info_sub
    list_chunk = b"LIST" + struct.pack("<I", len(info_payload)) + info_payload

    body = b""
    for cid, cdata in clean_chunks:
        body += cid + struct.pack("<I", len(cdata)) + cdata
        if len(cdata) % 2 != 0:
            body += b"\x00"
    body += list_chunk

    riff_header = b"RIFF" + struct.pack("<I", 4 + len(body)) + b"WAVE"
    new_wav = riff_header + body

    with open(path, "wb") as f:
        f.write(new_wav)

clean_wav_riff(wav_path, title)
print("[OK] WAV limpio y guardado")

# --- 3. LIMPIAR MP3 ---
m = MP3(mp3_path)
try:
    m.delete()
except Exception:
    pass
m = MP3(mp3_path)
m.tags = ID3()
m.tags.add(TIT2(encoding=3, text=[title]))
m.tags.add(TPE1(encoding=3, text=[artist]))
m.tags.add(TCOM(encoding=3, text=[composer]))
m.tags.add(TALB(encoding=3, text=[album]))
m.tags.add(TDRC(encoding=3, text=[year]))
m.tags.add(TRCK(encoding=3, text=[track]))
m.tags.add(TCON(encoding=3, text=[genre]))
m.save()
print("[OK] MP3 limpio y guardado")

# --- 4. VERIFICACIÓN ---
print("\n=== VERIFICACIÓN FINAL ===")
with wave.open(wav_path, "rb") as w:
    frames = w.getnframes()
    hz = w.getframerate()
    ch = w.getnchannels()
with open(wav_path, "rb") as f:
    d_wav_final = f.read()
print(f"WAV: {frames} frames, {hz} Hz, {ch} canales | Rastro Suno: {b'suno' in d_wav_final.lower()} | Rastro Lavf: {b'lavf' in d_wav_final.lower()}")

with open(mp3_path, "rb") as f:
    d_mp3_final = f.read()
print(f"MP3: Rastro Suno: {b'suno' in d_mp3_final.lower()} | Rastro Lavf: {b'lavf' in d_mp3_final.lower()}")
m_final = MP3(mp3_path)
print("MP3 Tags finales:")
for k in sorted(m_final.tags.keys()):
    print(f"   {k}: {m_final.tags[k]}")

duration_sec = frames / hz
mins = int(duration_sec // 60)
secs = int(duration_sec % 60)
print(f"DURACIÓN OFICIAL: {mins:02d}:{secs:02d} ({duration_sec:.2f} s)")
