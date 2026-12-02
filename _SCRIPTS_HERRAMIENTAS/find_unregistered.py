# -*- coding: utf-8 -*-
import json, re, os, sys

p_cat = r'C:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\catalogo_showcase\js\catalog.js'
with open(p_cat, 'r', encoding='utf-8') as f:
    text = f.read()

match = re.search(r'const\s+musicCatalog\s*=\s*(\[.*?\]);', text, re.DOTALL)
catalog = json.loads(match.group(1))

# Unregistered
unreg = []
for song in catalog:
    iswc = str(song.get('iswc') or '').strip()
    reg = song.get('registered')
    t = song.get('title')
    g = song.get('genre')
    mp3 = song.get('mp3')
    if t in ['Until the Morning Light', 'Sea of Clouds (Yun Hai Qian Shan)']:
        continue
    if (not reg) or (not iswc) or (iswc in ['-', 'null', 'None']) or ('trámite' in iswc.lower()):
        unreg.append({
            'title': t,
            'genre': g,
            'has_mp3': bool(mp3),
            'mp3_path': mp3
        })

print(f'Total pending works to analyze: {len(unreg)}')

# Search directories for lyric files matching these titles
search_roots = [
    r'D:\ARCHIVOS NEW2026\Descargas_C_Backup2025\JAZZ MUSIC EDU',
    r'C:\Users\Usuario\Desktop',
    r'C:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES'
]

# Build index of all .txt, .docx, .doc files
all_doc_files = []
for root in search_roots:
    if os.path.exists(root):
        for dp, _, fns in os.walk(root):
            for fn in fns:
                ext = os.path.splitext(fn)[1].lower()
                if ext in ['.txt', '.docx', '.doc', '.md'] and not fn.startswith('~$'):
                    all_doc_files.append((fn, os.path.join(dp, fn)))

for item in unreg:
    t = item['title'].lower().strip()
    clean_t = re.sub(r'[^\w\s]', '', t)
    words = [w for w in clean_t.split() if len(w) > 3]
    
    matches = []
    for fn, full_path in all_doc_files:
        fn_l = fn.lower()
        if clean_t in fn_l or t in fn_l:
            matches.append(full_path)
        elif len(words) >= 2 and all(w in fn_l for w in words[:2]):
            matches.append(full_path)
            
    item['matches'] = list(set(matches))

# Output report
for i, item in enumerate(unreg, 1):
    mp3_str = 'MP3 OK' if item['has_mp3'] else 'SIN MP3'
    lyrics_count = len(item['matches'])
    print(f"{i:02d}. {item['title']} [{mp3_str}] -> {lyrics_count} archivo(s) encontrados")
    for m in item['matches'][:2]:
        print(f"     -> {m}")

