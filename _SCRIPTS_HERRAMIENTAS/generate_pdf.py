# -*- coding: utf-8 -*-
import subprocess
import os

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
html_path = r"C:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_ESCENICO_SCAVENGERS.html"
pdf_path = r"C:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_ESCENICO_SCAVENGERS.pdf"

file_url = "file:///" + html_path.replace("\\", "/")

print("Generating PDF from HTML...")
res = subprocess.run([
    chrome_path,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    file_url
], capture_output=True, text=True)

if os.path.exists(pdf_path):
    print("SUCCESS: PDF compiled at:", pdf_path)
    print("Size:", os.path.getsize(pdf_path), "bytes")
else:
    print("Error:", res.stderr)

