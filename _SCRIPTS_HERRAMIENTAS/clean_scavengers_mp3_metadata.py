# -*- coding: utf-8 -*-
import os
import sys
import mutagen
from mutagen.id3 import ID3, TIT2, TPE1, TPE2, TALB, TCOM, TDRC, TRCK, TCON, TPUB, TCOP, COMM

sys.stdout.reconfigure(encoding='utf-8')

folder = r"C:\Users\Usuario\Desktop\AUDACITy MIX\Musical SCAVENGERS\MP3 musical"

TRACKS_CONFIG = {
    'T1 ': {'track': '1/18', 'title': '01. Preludio: La audición de Hugo (15 años)'},
    'T1A': {'track': '1/18', 'title': '01. Preludio: La audición de Hugo (15 años)'},
    'T2_': {'track': '2/18', 'title': '02. Nadie compra nuestra piel'},
    'T3_': {'track': '3/18', 'title': '03. Tenemos la pasta (El código de Los Frozen)'},
    'T4_': {'track': '4/18', 'title': '04. En mi jaula de cristal'},
    'T5_': {'track': '5/18', 'title': '05. Invitados sin invitación (El asalto a la gala)'},
    'T6_': {'track': '6/18', 'title': '06. Fuego en el salón de cristal (El flechazo)'},
    'T7_': {'track': '7/18', 'title': '07. Quién se queda junto a ti (Gran cierre Acto I)'},
    'T8_': {'track': '8/18', 'title': '08. Donald es la ley (Cacería en el puerto)'},
    'T9_': {'track': '9/18', 'title': '09. Bajo las grúas apagadas'},
    'T10': {'track': '10/18', 'title': '10. ¿De qué lado estás? (La fractura Hugo vs. Laura)'},
    'T11': {'track': '11/18', 'title': '11. La noche del fuego (El asalto al almacén)'},
    'T12': {'track': '12/18', 'title': '12. Cenizas en la marea (El cabreo de Hugo & Laura)'},
    'T13': {'track': '13/18', 'title': '13. No hay vuelta atrás (El gran clímax del Acto II)'},
    'T14': {'track': '14/18', 'title': '14. La marcha de los invisibles (El cerco a la torre)'},
    'T15': {'track': '15/18', 'title': '15. La grieta en el algoritmo (Megan vs. Donald)'},
    'T16': {'track': '16/18', 'title': '16. La caída del tiburón (El desmoronamiento)'},
    'T17': {'track': '17/18', 'title': '17. Fuego y sal (El abrazo en la escalinata)'},
    'T18': {'track': '18/18', 'title': '18. Epílogo final: ¿Es que no nos oís?'}
}

ALBUM = 'SCAVENGERS — El Musical'
ARTIST = 'The Research Band'
COMPOSER = 'Eduardo Ramírez de Cartagena'
YEAR = '2026'
GENRE = 'Rock Musical / Musical'
PUBLISHER = 'Khem Aura Records'
COPYRIGHT = '© 2026 Khem Aura Records / Eduardo Ramírez de Cartagena'
COMMENT_TEXT = 'SGAE Socio Nº 29.751. Khem Aura Records © 2026. Todos los derechos reservados.'

if not os.path.exists(folder):
    print(f"ERROR: No existe la carpeta {folder}")
    sys.exit(1)

files = sorted(os.listdir(folder))
print(f"=== DEPURACIÓN Y ETIQUETADO ID3 DE METADATOS SCAVENGERS ===")
print(f"Carpeta: {folder}\n")

processed_count = 0

for f in files:
    if not f.lower().endswith('.mp3'):
        continue
        
    cfg = None
    for prefix, info in TRACKS_CONFIG.items():
        if f.startswith(prefix) or prefix in f:
            cfg = info
            break
            
    if not cfg:
        print(f"⚠️ AVISO: Archivo no mapeado: {f}")
        continue
        
    file_path = os.path.join(folder, f)
    
    # 1. Wipe all existing ID3 tags completely
    try:
        old_id3 = ID3(file_path)
        old_id3.delete()
    except Exception:
        pass
        
    # 2. Build fresh standard ID3v2.3 tags
    id3 = ID3()
    id3.add(TIT2(encoding=3, text=cfg['title']))
    id3.add(TPE1(encoding=3, text=ARTIST))
    id3.add(TPE2(encoding=3, text=ARTIST))
    id3.add(TALB(encoding=3, text=ALBUM))
    id3.add(TCOM(encoding=3, text=COMPOSER))
    id3.add(TDRC(encoding=3, text=YEAR))
    id3.add(TRCK(encoding=3, text=cfg['track']))
    id3.add(TCON(encoding=3, text=GENRE))
    id3.add(TPUB(encoding=3, text=PUBLISHER))
    id3.add(TCOP(encoding=3, text=COPYRIGHT))
    id3.add(COMM(encoding=3, lang='spa', desc='', text=COMMENT_TEXT))
    
    id3.save(file_path, v2_version=3)
    processed_count += 1
    
    # 3. Verify
    v = ID3(file_path)
    title_v = v.get('TIT2', '?')
    track_v = v.get('TRCK', '?')
    artist_v = v.get('TPE1', '?')
    album_v = v.get('TALB', '?')
    print(f"[{track_v}] ✓ {title_v}")
    print(f"       Archivo: {f}")
    print(f"       Artista: {artist_v} | Álbum: {album_v} | Año: {v.get('TDRC', '?')}")

print(f"\n=======================================================")
print(f"Proceso finalizado: {processed_count} archivos MP3 depurados y etiquetados con éxito.")
print(f"=======================================================")

