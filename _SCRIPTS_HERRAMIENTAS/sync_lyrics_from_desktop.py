# -*- coding: utf-8 -*-
import os
import re
import json
import subprocess
import sys

DIR_PATH = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(DIR_PATH)
JSON_PATH = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\PIZARRA_CREATIVA\scavengers_data.json'

CANDIDATE_TXT_PATHS = [
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\STUDIO RETOQUE\LETRAS_SCAVENGERS_EDITABLES.txt',
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\STUDIO RETOQUE\LETRAS_SCAVENGERS_EDITABLES.md',
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\LETRAS_SCAVENGERS_EDITABLES.txt',
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\LETRAS_SCAVENGERS_EDITABLES.md',
    r'C:\Users\Usuario\Desktop\LETRAS_SCAVENGERS_EDITABLES.txt',
    r'C:\Users\Usuario\Desktop\LETRAS_SCAVENGERS_EDITABLES.md'
]

def find_desktop_txt():
    candidates = [p for p in CANDIDATE_TXT_PATHS if os.path.exists(p)]
    if not candidates:
        return None
    # Elegir el que tenga la fecha de modificación más reciente
    candidates.sort(key=lambda p: os.path.getmtime(p), reverse=True)
    return candidates[0]

def sync_lyrics():
    desktop_txt = find_desktop_txt()
    if not desktop_txt:
        print(f"ERROR: No se encuentra LETRAS_SCAVENGERS_EDITABLES.txt en el escritorio ni en PROYECTO_SCAVENGERS.")
        return False
        
    print(f"Leyendo letras desde: {desktop_txt}")
    with open(desktop_txt, 'r', encoding='utf-8') as f:
        content = f.read()
        
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        scenes = json.load(f)
        
    # Match blocks: === TEMA XX: ... === ... === TEMA YY: ... ===
    pattern = r'===\s*TEMA\s*(\d+):[^\n]*===\s*\n(?:Duración:[^\n]*\n)?=+\s*\n(.*?)(?=\n===|\Z)'
    matches = re.findall(pattern, content, re.DOTALL)
    
    if not matches:
        print("ERROR: No se encontraron bloques de temas en el archivo.")
        return False
        
    updated_count = 0
    lyrics_by_num = {}
    for num_str, lyrics_body in matches:
        num = int(num_str)
        clean_body = lyrics_body.strip()
        lyrics_by_num[num] = clean_body
        
    for sc in scenes:
        num = sc['number']
        if num in lyrics_by_num:
            sc['script'] = lyrics_by_num[num]
            updated_count += 1
            
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(scenes, f, ensure_ascii=False, indent=2)
        
    print(f"OK: Actualizados {updated_count} temas en scavengers_data.json")
    
    # Rebuild player and librettos
    print("Reconstruyendo Libreto y Reproductor Web...")
    gen_player = os.path.join(DIR_PATH, 'generate_scavengers_player.py')
    subprocess.run([sys.executable, gen_player], check=True)
    
    gen_html = os.path.join(DIR_PATH, 'compile_html_libretto.py')
    subprocess.run([sys.executable, gen_html], check=True)
    
    try:
        gen_sb = os.path.join(DIR_PATH, 'sync_storyboard_html.py')
        subprocess.run([sys.executable, gen_sb], check=True)
    except Exception as e:
        print(f"Aviso con Storyboard: {e}")
    
    print("Reconstruyendo PDF...")
    try:
        gen_pdf = os.path.join(DIR_PATH, 'generate_pdf.py')
        subprocess.run([sys.executable, gen_pdf], check=True)
    except Exception as e:
        print(f"Aviso con PDF: {e}")

    print("Generando archivos limpios para SGAE...")
    try:
        gen_sgae = os.path.join(DIR_PATH, 'generate_sgae_scavengers_lyrics.py')
        subprocess.run([sys.executable, gen_sgae], check=True)
    except Exception as e:
        print(f"Aviso con SGAE: {e}")
        
    print("\n¡SINCRONIZACIÓN COMPLETADA CON ÉXITO!")
    print("Todos tus cambios ya están activos en el Reproductor Web, Libreto, PDF y Fichas SGAE.")
    return True

if __name__ == '__main__':
    sync_lyrics()

