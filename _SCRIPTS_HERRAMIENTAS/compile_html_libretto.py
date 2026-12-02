# -*- coding: utf-8 -*-
import sys
import re
import html

sys.stdout.reconfigure(encoding='utf-8')

# Read LIBRETO_ESCENICO_SCAVENGERS.md
md_path = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_ESCENICO_SCAVENGERS.md'
with open(md_path, encoding='utf-8') as f:
    md_content = f.read()

# CSS Template with complete Screen & Print Styles
CSS = """
:root {
  --bg-main: #0b0f19;
  --bg-card: rgba(17, 24, 39, 0.85);
  --bg-story: rgba(30, 41, 59, 0.6);
  --border-card: rgba(255, 255, 255, 0.1);
  --border-act: #f59e0b;
  --text-main: #f3f4f6;
  --text-muted: #9ca3af;
  --gold: #f59e0b;
  --cyan: #38bdf8;
  --pink: #f43f5e;
  --purple: #c084fc;
  --red: #ef4444;
  --green: #10b981;
}

/* LIGHT THEME (ON-SCREEN TOGGLE) */
body.light-theme {
  --bg-main: #f8fafc;
  --bg-card: #ffffff;
  --bg-story: #f1f5f9;
  --border-card: #e2e8f0;
  --border-act: #d97706;
  --text-main: #111827;
  --text-muted: #64748b;
  --gold: #b45309;
  --cyan: #0284c7;
  --pink: #e11d48;
  --purple: #7e22ce;
  --red: #dc2626;
  --green: #059669;
  background-image: none !important;
}

body.light-theme .cover {
  background: #ffffff !important;
  border-color: #cbd5e1 !important;
  box-shadow: 0 4px 20px rgba(0,0,0,0.06) !important;
}
body.light-theme .cover-title { color: #0f172a !important; text-shadow: none !important; }
body.light-theme .act-title { color: #0f172a !important; }
body.light-theme .scene-title { color: #0f172a !important; }
body.light-theme .act-header {
  background: #f1f5f9 !important;
  border-top-color: #0f172a !important;
  border-bottom-color: #0f172a !important;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  background-color: var(--bg-main);
  color: var(--text-main);
  font-family: 'Lora', Georgia, serif;
  font-size: 17px;
  line-height: 1.8;
  padding: 2rem 1rem 6rem;
  background-image: 
    radial-gradient(at 0% 0%, rgba(56, 189, 248, 0.08) 0px, transparent 50%),
    radial-gradient(at 100% 100%, rgba(244, 63, 94, 0.07) 0px, transparent 50%);
  background-attachment: fixed;
  transition: background-color 0.3s, color 0.3s;
}

.container {
  max-width: 900px;
  margin: 0 auto;
}

/* TOP BAR */
.top-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 1.5rem;
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 8px;
  margin-bottom: 2rem;
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
  backdrop-filter: blur(8px);
}

.nav-actions {
  display: flex;
  gap: 0.8rem;
}

.btn-nav {
  background: rgba(255, 255, 255, 0.08);
  color: var(--text-main);
  border: 1px solid var(--border-card);
  padding: 0.45rem 1rem;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
}
.btn-nav:hover {
  background: var(--cyan);
  color: #000;
}

.btn-print {
  background: var(--gold);
  color: #000;
  border: none;
  padding: 0.45rem 1.2rem;
  border-radius: 6px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s;
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
}
.btn-print:hover {
  background: #fbbf24;
  transform: translateY(-1px);
}

/* COVER */
.cover {
  text-align: center;
  padding: 3.5rem 2rem;
  background: linear-gradient(180deg, rgba(20, 30, 48, 0.95) 0%, rgba(12, 17, 29, 0.98) 100%);
  border: 2px solid rgba(245, 158, 11, 0.4);
  border-radius: 12px;
  margin-bottom: 3rem;
  box-shadow: 0 15px 35px rgba(0,0,0,0.6);
}

.cover-badge {
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
  font-weight: 800;
  letter-spacing: 4px;
  text-transform: uppercase;
  color: var(--gold);
  margin-bottom: 1rem;
}

.cover-title {
  font-family: 'Cinzel', serif;
  font-size: 3.6rem;
  font-weight: 900;
  letter-spacing: 6px;
  color: #fff;
  margin-bottom: 0.5rem;
  text-shadow: 0 0 20px rgba(245, 158, 11, 0.3);
}

.cover-subtitle {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.2rem;
  font-weight: 500;
  color: var(--cyan);
  margin-bottom: 1.5rem;
}

.cover-meta {
  font-family: 'Montserrat', sans-serif;
  font-size: 0.9rem;
  color: var(--text-muted);
  line-height: 1.6;
}

/* DRAMATIS PERSONAE */
.personae-box {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 10px;
  padding: 2rem;
  margin-bottom: 3rem;
}

.personae-title {
  font-family: 'Cinzel', serif;
  font-size: 1.5rem;
  color: var(--gold);
  margin-bottom: 1.2rem;
  border-bottom: 1px solid rgba(245, 158, 11, 0.3);
  padding-bottom: 0.5rem;
}

.personae-list {
  list-style: none;
}

.personae-list li {
  margin-bottom: 1rem;
  font-size: 0.95rem;
}

/* ACT DIVIDERS */
.act-header {
  margin: 4rem 0 2.5rem;
  text-align: center;
  padding: 2rem 1.5rem;
  background: linear-gradient(90deg, transparent, rgba(245, 158, 11, 0.12), transparent);
  border-top: 2px solid var(--border-act);
  border-bottom: 2px solid var(--border-act);
}

.act-title {
  font-family: 'Cinzel', serif;
  font-size: 2.2rem;
  font-weight: 800;
  color: #fff;
  letter-spacing: 3px;
  margin-bottom: 0.3rem;
}

.act-timing {
  font-family: 'Montserrat', sans-serif;
  font-size: 0.9rem;
  color: var(--gold);
  font-weight: 600;
  letter-spacing: 1px;
}

/* SCENE CARD */
.scene-card {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 10px;
  padding: 2.2rem;
  margin-bottom: 2.5rem;
  box-shadow: 0 8px 25px rgba(0,0,0,0.4);
}

.scene-header {
  margin-bottom: 1.5rem;
  border-bottom: 1px solid var(--border-card);
  padding-bottom: 1rem;
}

.scene-title {
  font-family: 'Cinzel', serif;
  font-size: 1.6rem;
  color: #fff;
  font-weight: 700;
  margin-bottom: 0.4rem;
}

.scene-meta {
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
  color: var(--cyan);
  display: flex;
  flex-wrap: wrap;
  gap: 1.2rem;
}

.scene-meta span {
  display: inline-block;
}

/* STORY BLOCK */
.story-block {
  background: var(--bg-story);
  border-left: 4px solid var(--cyan);
  border-radius: 0 8px 8px 0;
  padding: 1.2rem 1.5rem;
  margin-bottom: 2rem;
  font-style: italic;
  font-size: 0.95rem;
  line-height: 1.7;
  color: #e5e7eb;
}
body.light-theme .story-block { color: #1e293b !important; }

.story-heading {
  font-family: 'Montserrat', sans-serif;
  font-style: normal;
  font-size: 0.85rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--cyan);
  margin-bottom: 0.5rem;
}

/* LYRICS */
.lyrics-heading {
  font-family: 'Montserrat', sans-serif;
  font-size: 0.85rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--gold);
  margin-bottom: 1.2rem;
}

.lyrics-content {
  font-family: 'Lora', Georgia, serif;
  font-size: 1.05rem;
  line-height: 1.9;
}

/* SPEAKER LABELS */
.speaker-hugo {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--cyan);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-laura {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--pink);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-megan {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--purple);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-donald {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--red);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-todos {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--gold);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-coro {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--green);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-tribunal {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--text-muted);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.speaker-duet {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
  color: var(--pink);
  display: block;
  margin-top: 1.2rem;
  margin-bottom: 0.2rem;
}

.stage-fx {
  font-style: italic;
  color: var(--text-muted);
  margin: 0.8rem 0;
  display: block;
}

/* ====================================================================
   FLAWLESS PRINT & PDF STYLESHEET
   Pure white paper, deep crisp black typography, zero blank pages
   ==================================================================== */
@media print {
  @page {
    size: A4;
    margin: 18mm 16mm 20mm 16mm;
  }

  *, *:before, *:after {
    box-shadow: none !important;
    text-shadow: none !important;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }

  html, body {
    background: #ffffff !important;
    color: #111827 !important;
    font-size: 11pt !important;
    line-height: 1.6 !important;
    padding: 0 !important;
    margin: 0 !important;
    background-image: none !important;
  }

  .container {
    max-width: 100% !important;
    margin: 0 !important;
    padding: 0 !important;
  }

  .top-nav {
    display: none !important;
  }

  /* COVER PAGE */
  .cover {
    background: #ffffff !important;
    border: 2px solid #111827 !important;
    border-radius: 8px !important;
    padding: 35mm 15mm !important;
    margin: 0 0 20mm 0 !important;
    page-break-after: always !important;
    break-after: page !important;
    text-align: center !important;
  }

  .cover-badge {
    color: #4b5563 !important;
    font-size: 10pt !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    margin-bottom: 12mm !important;
  }

  .cover-title {
    color: #111827 !important;
    font-size: 36pt !important;
    font-weight: 900 !important;
    letter-spacing: 5px !important;
    margin-bottom: 6mm !important;
  }

  .cover-subtitle {
    color: #374151 !important;
    font-size: 14pt !important;
    font-weight: 600 !important;
    margin-bottom: 14mm !important;
  }

  .cover-meta {
    color: #4b5563 !important;
    font-size: 10pt !important;
    line-height: 1.8 !important;
  }

  /* DRAMATIS PERSONAE */
  .personae-box {
    background: #f8fafc !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 6px !important;
    padding: 6mm 8mm !important;
    margin-bottom: 10mm !important;
    page-break-after: always !important;
    break-after: page !important;
  }

  .personae-title {
    color: #111827 !important;
    font-size: 16pt !important;
    font-weight: 800 !important;
    border-bottom: 2px solid #111827 !important;
    padding-bottom: 3mm !important;
    margin-bottom: 5mm !important;
  }

  .personae-list li {
    color: #1f2937 !important;
    font-size: 10pt !important;
    margin-bottom: 3.5mm !important;
    line-height: 1.5 !important;
  }

  .personae-list li strong {
    color: #111827 !important;
  }

  /* ACT HEADERS - Break BEFORE, but DO NOT break after! Scene follows immediately below */
  .act-header {
    background: #f1f5f9 !important;
    border-top: 3px solid #111827 !important;
    border-bottom: 3px solid #111827 !important;
    padding: 6mm 10mm !important;
    margin: 6mm 0 8mm 0 !important;
    text-align: center !important;
    page-break-before: always !important;
    break-before: page !important;
    page-break-after: avoid !important;
    break-after: avoid !important;
  }

  .act-title {
    color: #111827 !important;
    font-size: 20pt !important;
    font-weight: 800 !important;
    letter-spacing: 2px !important;
    margin-bottom: 2mm !important;
  }

  .act-timing {
    color: #4b5563 !important;
    font-size: 10pt !important;
    font-weight: 700 !important;
  }

  /* SCENE CARD - Flow naturally */
  .scene-card {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 6px !important;
    padding: 6mm 8mm !important;
    margin-bottom: 8mm !important;
    page-break-inside: auto !important;
    break-inside: auto !important;
  }

  .scene-header {
    border-bottom: 1.5px solid #111827 !important;
    padding-bottom: 2.5mm !important;
    margin-bottom: 3.5mm !important;
    page-break-after: avoid !important;
    break-after: avoid !important;
  }

  .scene-title {
    color: #111827 !important;
    font-size: 14pt !important;
    font-weight: 800 !important;
    margin-bottom: 1.5mm !important;
  }

  .scene-meta {
    color: #4b5563 !important;
    font-size: 9pt !important;
    gap: 6mm !important;
  }

  .scene-meta strong {
    color: #111827 !important;
  }

  /* STORY BLOCK */
  .story-block {
    background: #f8fafc !important;
    border-left: 3.5px solid #0284c7 !important;
    border-radius: 0 4px 4px 0 !important;
    padding: 4mm 6mm !important;
    margin-bottom: 5mm !important;
    color: #1e293b !important;
    font-size: 10pt !important;
    line-height: 1.55 !important;
    page-break-inside: avoid !important;
    break-inside: avoid !important;
  }

  .story-heading {
    color: #0369a1 !important;
    font-size: 8.5pt !important;
    font-weight: 800 !important;
    margin-bottom: 1.5mm !important;
  }

  /* LYRICS */
  .lyrics-block {
    page-break-inside: auto !important;
    break-inside: auto !important;
  }

  .lyrics-heading {
    color: #374151 !important;
    font-size: 8.5pt !important;
    font-weight: 800 !important;
    margin-bottom: 3mm !important;
    page-break-after: avoid !important;
    break-after: avoid !important;
  }

  .lyrics-content {
    color: #111827 !important;
    font-size: 10.5pt !important;
    line-height: 1.65 !important;
  }

  /* SPEAKER LABELS */
  .speaker-hugo, 
  .speaker-laura, 
  .speaker-megan, 
  .speaker-donald, 
  .speaker-todos, 
  .speaker-coro, 
  .speaker-tribunal, 
  .speaker-duet {
    color: #111827 !important;
    font-weight: 800 !important;
    font-size: 10pt !important;
    display: block !important;
    margin-top: 3.5mm !important;
    margin-bottom: 1mm !important;
    page-break-after: avoid !important;
    break-after: avoid !important;
    letter-spacing: 0.5px !important;
  }

  .stage-fx {
    color: #64748b !important;
    font-size: 9.5pt !important;
    font-style: italic !important;
    margin: 2mm 0 !important;
    display: block !important;
  }
}
"""

def parse_md_to_html(md_text):
    html_parts = []
    
    # Dramatis personae block from MD
    m_pers = re.search(r'## 👥 PERSONAJES PRINCIPALES([\s\S]*?)---', md_text)
    personae_html = ""
    if m_pers:
        raw_p = m_pers.group(1).strip()
        lines = [l.strip() for l in raw_p.split('\n') if l.strip().startswith('*')]
        personae_html += '<div class="personae-box">\n<h2 class="personae-title">👥 Personajes Principales</h2>\n<ul class="personae-list">\n'
        for l in lines:
            line_html = re.sub(r'^\*\s*\*\*([^*]+)\*\*(.*)$', r'<li><strong>\1</strong>\2</li>', l)
            line_html = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', line_html)
            personae_html += f"  {line_html}\n"
        personae_html += '</ul>\n</div>\n'

    # Scene matcher
    scene_regex = re.compile(r'###\s*(\d+)\.\s*([^\n]+)\s*\*Duración:\s*([^\*]+)\*\s*\*Personajes:\s*([^\*]+)\*\s*#### 📖 Historia y Contexto Escénico:\s*> \*([\s\S]*?)\*\s*#### 🎙️ Letra del Tema:\s*([\s\S]*?)(?=(?:###\s*\d+\.|\Z|## 🎬|====================================================================))')

    scenes = scene_regex.findall(md_text)
    
    # Process acts and scenes
    current_act_num = 0
    
    for s_num, s_title, s_dur, s_chars, s_story, s_lyrics in scenes:
        num = int(s_num)
        
        # Determine Act
        act_num = 1 if num <= 7 else (2 if num <= 13 else 3)
        if act_num != current_act_num:
            current_act_num = act_num
            act_names = {
                1: ("ACTO I: LA SEMILLA Y EL FLECHAZO", "26:24 (Música pura) / ~32:00 (Duración escénica)"),
                2: ("ACTO II: LA FRACTURA Y EL FUEGO", "27:46 (Música pura) / ~32:00 (Duración escénica)"),
                3: ("ACTO III: LA BATALLA DE LA CIUDAD Y EL DESPERTAR", "21:43 (Música pura) / ~27:30 (Duración escénica)")
            }
            atitle, atime = act_names[act_num]
            html_parts.append(f"""
<div class="act-header" id="acto-{act_num}">
  <h2 class="act-title">{atitle}</h2>
  <div class="act-timing">⏱️ {atime}</div>
</div>
""")
            
        # Format lyrics
        formatted_lyrics_lines = []
        for line in s_lyrics.strip().split('\n'):
            l = line.strip()
            if not l:
                formatted_lyrics_lines.append('<br>')
                continue
                
            # Speaker tags
            if l.startswith('**') and l.endswith('**:'):
                l = l[:-1]
            m_spk = re.match(r'^\*\*([^*]+)\:\*\*(.*)$', l)
            if m_spk:
                spk = m_spk.group(1).strip()
                rest = m_spk.group(2).strip()
                
                spk_cls = "speaker-todos"
                if 'HUGO' in spk and not ('LAURA' in spk or 'MEGAN' in spk): spk_cls = "speaker-hugo"
                elif 'LAURA' in spk and not ('HUGO' in spk or 'MEGAN' in spk): spk_cls = "speaker-laura"
                elif 'MEGAN' in spk and not ('HUGO' in spk or 'LAURA' in spk): spk_cls = "speaker-megan"
                elif 'DONALD' in spk: spk_cls = "speaker-donald"
                elif 'CORO' in spk or 'EJECUTIVOS' in spk: spk_cls = "speaker-coro"
                elif 'TRIBUNAL' in spk: spk_cls = "speaker-tribunal"
                elif 'LAURA Y MEGAN' in spk: spk_cls = "speaker-duet"
                elif 'HUGO Y LAURA' in spk: spk_cls = "speaker-duet"
                
                formatted_lyrics_lines.append(f'<span class="{spk_cls}">[{spk}]</span>')
                if rest:
                    formatted_lyrics_lines.append(f'{rest}<br>')
                continue
                
            # Stage FX line
            if l.startswith('*(') and l.endswith(')*'):
                formatted_lyrics_lines.append(f'<span class="stage-fx">{l}</span>')
                continue
                
            # Normal lyrical line
            formatted_lyrics_lines.append(f'{l}<br>')
            
        lyrics_html = '\n'.join(formatted_lyrics_lines)
        
        scene_html = f"""
<div class="scene-card" id="scene-{num}">
  <div class="scene-header">
    <h3 class="scene-title">{num}. {s_title}</h3>
    <div class="scene-meta">
      <span>⏱️ <strong>Duración:</strong> {s_dur}</span>
      <span>👥 <strong>Personajes:</strong> {s_chars}</span>
    </div>
  </div>
  
  <div class="story-block">
    <div class="story-heading">📖 Historia y Contexto Escénico</div>
    <p>{s_story.strip()}</p>
  </div>
  
  <div class="lyrics-block">
    <div class="lyrics-heading">🎙️ Letra del Tema</div>
    <div class="lyrics-content">
      {lyrics_html}
    </div>
  </div>
</div>
"""
        html_parts.append(scene_html)
        
    full_body = '\n'.join(html_parts)
    
    full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SCAVENGERS — Libreto Escénico Completo (Musical 90')</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,600&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
{CSS}
  </style>
</head>
<body>

<div class="container">

  <div class="top-nav">
    <div><strong>TRBAND / Khem Aura Records</strong> — Musical SCAVENGERS</div>
    <div class="nav-actions">
      <button class="btn-nav" id="btnThemeToggle" onclick="toggleTheme()">🌓 Modo Lectura (Claro / Oscuro)</button>
      <button class="btn-print" onclick="window.print()">🖨️ Imprimir / Guardar PDF</button>
    </div>
  </div>

  <div class="cover">
    <div class="cover-badge">EL MUSICAL EN FORMATO ÓPERA ROCK EN DIRECTO (LIVE ON STAGE)</div>
    <h1 class="cover-title">SCAVENGERS</h1>
    <div style="text-align: center; margin: 20px 0;">
      <img src="Portada del musical FINAL.jpg" style="max-height: 430px; width: auto; max-width: 90%; border-radius: 8px; box-shadow: 0 10px 30px rgba(0,0,0,0.6); display: inline-block;" alt="SCAVENGERS — El Musical (A Rock Opera Musical · Live on Stage)">
    </div>
    <div class="cover-subtitle">Libreto Teatral, Guión Escénico y Canciones del Musical</div>
    <div class="cover-meta">
      <strong>Autor, Compositor y Productor:</strong> Eduardo Ramírez de Cartagena (TRBAND / SGAE Nº 29.751 / Khem Aura Records)<br>
      <strong>Estructura:</strong> 19 Temas (Obertura + 18 Escenas en 3 Actos) | <strong>Duración Escénica:</strong> ~90-92 minutos<br>
      Khem Aura Records &copy; 2026. Todos los derechos reservados.
    </div>
  </div>

  {personae_html}

  {full_body}

  <div class="personae-box" style="text-align: center; margin-top: 4rem;">
    <h3 style="font-family: 'Cinzel', serif; color: var(--gold); margin-bottom: 0.5rem;">SCAVENGERS — FIN DE LA OBRA</h3>
    <p style="font-size: 0.9rem; color: var(--text-muted);">
      Registrado en el Registro de la Propiedad Intelectual / SGAE (Socio Nº 29.751).<br>
      Diseñado para montaje escénico, ensayos de elenco y producción musical.
    </p>
  </div>

</div>

<script>
  function toggleTheme() {{
    document.body.classList.toggle('light-theme');
    const isLight = document.body.classList.contains('light-theme');
    localStorage.setItem('scavengers_theme', isLight ? 'light' : 'dark');
  }}
  
  // Restore user theme preference if any
  if (localStorage.getItem('scavengers_theme') === 'light') {{
    document.body.classList.add('light-theme');
  }}
</script>

</body>
</html>
"""
    return full_html

html_content = parse_md_to_html(md_content)

out_html_escenico = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_ESCENICO_SCAVENGERS.html'
out_html_mano = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_DE_MANO_SCAVENGERS.html'

with open(out_html_escenico, 'w', encoding='utf-8') as f:
    f.write(html_content)
print(f"Written: {out_html_escenico} ({len(html_content)} characters)")

with open(out_html_mano, 'w', encoding='utf-8') as f:
    f.write(html_content)
print(f"Updated: {out_html_mano}")
