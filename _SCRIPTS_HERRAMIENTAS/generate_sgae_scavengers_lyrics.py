# -*- coding: utf-8 -*-
import os
import re
import json
import shutil

DIR_PATH = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(DIR_PATH)
JSON_PATH = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\PIZARRA_CREATIVA\scavengers_data.json'

OUTPUT_DIRS = [
    os.path.join(PROJECT_ROOT, 'LETRAS_SGAE', 'SCAVENGERS'),
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\LETRAS_SGAE_SCAVENGERS'
]

def clean_for_sgae(raw_text):
    """
    Cleans markdown formatting and prompt artifacts to produce clean lyrics for SGAE registration.
    """
    if not raw_text:
        return ""
    text = raw_text.replace('\u2011', '-')
    lines = text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        l = line.strip()
        if not l:
            if cleaned_lines and cleaned_lines[-1] != "":
                cleaned_lines.append("")
            continue
            
        # Remove chord brackets: [C], [Am], etc.
        l = re.sub(r'\[[A-G][#b]?(?:m|maj7|min7|m7|m7b5|7|9|add9|sus4|sus2|dim)?\]', '', l).strip()
        
        # Remove double asterisks around characters: **HUGO:** -> HUGO:
        l = re.sub(r'^\*\*(.*?)\*\*', r'\1', l).strip()
        
        # Remove internal markdown bold: **texto** -> texto
        l = re.sub(r'\*\*(.*?)\*\*', r'\1', l).strip()
        
        # Clean extra spaces
        l = re.sub(r'  +', ' ', l)
        
        cleaned_lines.append(l)
        
    return '\n'.join(cleaned_lines).strip()

def generate_sgae_files():
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        scenes = json.load(f)
        
    for out_dir in OUTPUT_DIRS:
        os.makedirs(out_dir, exist_ok=True)
        
    all_lyrics_text = []
    all_lyrics_text.append("=" * 80)
    all_lyrics_text.append("SCAVENGERS — EL MUSICAL (ÓPERA ROCK 90')")
    all_lyrics_text.append("LETRAS COMPLETAS PARA REGISTRO EN SGAE (REPERTORIO Y GRAN DERECHO)")
    all_lyrics_text.append("Autor de Letras y Música: Eduardo Ramírez de Cartagena De Gabriel")
    all_lyrics_text.append("Socio SGAE Nº 29.751 | Titularidad: 100% Letra / 100% Música")
    all_lyrics_text.append("=" * 80 + "\n\n")
    
    file_count = 0
    
    for sc in scenes:
        num = sc['number']
        raw_title = sc['title']
        clean_title = re.sub(r'^\d+\.\s*', '', raw_title).strip()
        duration = sc.get('duration', 'N/A')
        act = sc.get('act', 1)
        
        clean_script = clean_for_sgae(sc.get('script', ''))
        
        header = f"""================================================================================
TÍTULO DE LA OBRA: {clean_title.upper()}
AUTOR DE LA LETRA: Eduardo Ramírez de Cartagena De Gabriel (Socio SGAE Nº 29.751)
COMPOSITOR DE LA MÚSICA: Eduardo Ramírez de Cartagena De Gabriel (Socio SGAE Nº 29.751)
TITULARIDAD: 100% Compositor / 100% Letrista
GÉNERO: Ópera Rock / Teatro Musical
OBRA: SCAVENGERS - EL MUSICAL (Acto {act} - Tema {num:02d} de 18)
DURACIÓN ESTIMADA: {duration}
================================================================================

"""
        full_content = header + clean_script + "\n"
        
        # Safe filename
        safe_name = re.sub(r'[^a-zA-Z0-9áéíóúÁÉÍÓÚñÑ_ -]', '', clean_title).replace(' ', '_').upper()
        filename = f"{num:02d}_{safe_name}_SGAE.txt"
        
        for out_dir in OUTPUT_DIRS:
            target_path = os.path.join(out_dir, filename)
            with open(target_path, 'w', encoding='utf-8') as f:
                f.write(full_content)
                
        all_lyrics_text.append(full_content)
        all_lyrics_text.append("\n" + "-" * 80 + "\n\n")
        file_count += 1

    # Add Intermezzo entry
    intermezzo_header = """================================================================================
TÍTULO DE LA OBRA: INTERMEZZO (SCAVENGERS)
COMPOSITOR DE LA MÚSICA: Eduardo Ramírez de Cartagena De Gabriel (Socio SGAE Nº 29.751)
TITULARIDAD: 100% Compositor
GÉNERO: Rock Progresivo / Obra Instrumental Escénica
OBRA: SCAVENGERS - EL MUSICAL (Intermezzo Instrumental entre Actos)
DURACIÓN: 03:54
TIPO: 100% Instrumental (Sin texto lingüístico)
================================================================================

(Pieza musical instrumental para transiciones escénicas e intermedios del musical SCAVENGERS).
"""
    intermezzo_filename = "19_INTERMEZZO_MUSICAL_INSTRUMENTAL_SGAE.txt"
    for out_dir in OUTPUT_DIRS:
        with open(os.path.join(out_dir, intermezzo_filename), 'w', encoding='utf-8') as f:
            f.write(intermezzo_header)
            
    all_lyrics_text.append(intermezzo_header)
    
    # Save unified file
    unified_content = '\n'.join(all_lyrics_text)
    for out_dir in OUTPUT_DIRS:
        unified_path = os.path.join(out_dir, "TODAS_LAS_LETRAS_SGAE_SCAVENGERS.txt")
        with open(unified_path, 'w', encoding='utf-8') as f:
            f.write(unified_content)
            
    print(f"OK: Generados {file_count + 1} archivos SGAE en:")
    for out_dir in OUTPUT_DIRS:
        print(f"  -> {out_dir}")

if __name__ == '__main__':
    generate_sgae_files()
