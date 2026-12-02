# -*- coding: utf-8 -*-
import json
import html
import os
import sys

sys.path.append(r'C:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES')
from compile_complete_scavengers_libretto import clean_lyrics_for_stage, SCENE_STORIES, SCENE_META

json_p = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\PIZARRA_CREATIVA\scavengers_data.json'
with open(json_p, 'r', encoding='utf-8') as f:
    scenes = json.load(f)

mp3_files = [
    'T1 prelude_Es que no me ois OK.mp3',
    'T2_Nadie compra nuestra piel.mp3',
    'T3_Tenemos la pasta, tenemos el control.mp3',
    'T4_En mi jaula de cristal.mp3',
    'T5_Invitados sin invitacion.mp3',
    'T6_Fuego en el salon de cristal OK.mp3',
    'T7_Quién se queda junto a ti.mp3',
    'T8_Donald es la ley.mp3',
    'T9_Bajo las grúas apagadas.mp3',
    'T10_De que lado estas.mp3',
    'T11_LA NOCHE DEL FUEGO.mp3',
    'T12_CENIZAS EN LA MAREA.mp3',
    'T13_NO HAY VUELTA ATRÁS.mp3',
    'T14_La marcha de los invisibles.mp3',
    'T15_La grieta en el algoritmo.mp3',
    'T16_La caída del tiburón.mp3',
    'T17_Fuego y sal.mp3',
    'T18_Es que no me ois FINAL.mp3'
]

SCENE_IMAGES = {
    1: {
        'file': 'scavengers_t1_audicion_hugo.jpg',
        'caption': 'Hugo (15 años) expulsado bajo la lluvia torrencial frente a las columnas de la academia tras el rechazo del tribunal.'
    },
    2: {
        'file': 'scavengers_t2_nadie_compra_nuestra_piel.jpg',
        'caption': 'El Tinglado 4 del puerto: bidones de fuego, grafitis de neón y Laura desgarrando el soul con la Dissonance Crew a 145 BPM.'
    },
    3: {
        'file': 'scavengers_t3_tenemos_la_pasta.jpg',
        'caption': 'Donald (el niñato rubio heredero con collares dorados y abrigo de pieles blanco) y sus ejecutivos serviles (Los Frozen) en la planta 60.'
    },
    4: {
        'file': 'scavengers_t4_jaula_de_cristal.jpg',
        'caption': 'Megan frente a la inmensa cristalera de la planta 60, contemplando en soledad el abismo de la ciudad y el muelle humeante en la penumbra.'
    },
    5: {
        'file': 'scavengers_t5_invitados_sin_invitacion.jpg',
        'caption': 'La Dissonance Crew asaltando la furgoneta de catering, enfundados en esmóquines rotos y escondiendo instrumentos bajo bandejas de plata.'
    },
    6: {
        'file': 'scavengers_t6_fuego_en_el_salon.jpg',
        'caption': 'El Gran Salón Dorado del hotel con copas rotas y el flechazo eléctrico cara a cara entre Laura y Megan.'
    },
    7: {
        'file': 'scavengers_t7_quien_se_queda_junto_a_ti.jpg',
        'caption': 'El espigón del muelle en la madrugada brumosa con toda la hermandad reunida frente al mar al amanecer.'
    },
    8: {
        'file': 'scavengers_t8_donald_es_la_ley.jpg',
        'caption': 'Donald y la seguridad privada armando la cacería nocturna en el laberinto de contenedores del muelle.'
    },
    9: {
        'file': 'scavengers_t9_bajo_las_gruas.jpg',
        'caption': 'Laura rasgueando la guitarra eléctrica apagada y Megan confesando sus secretos íntimos bajo la monumental grúa pórtico iluminada por la luna.'
    },
    10: {
        'file': 'scavengers_t10_de_que_lado_estas.jpg',
        'caption': 'Duelo dramático cara a cara en el Tinglado 4: Hugo acusador y dolido frente a Laura defendiendo a Megan con orgullo indomable.'
    },
    11: {
        'file': 'scavengers_t11_la_noche_del_fuego.jpg',
        'caption': 'El asalto violento y las llamas en el almacén portuario: las excavadoras derribando las paredes metálicas.'
    },
    12: {
        'file': 'scavengers_t12_cenizas_en_la_marea.jpg',
        'caption': 'Renacimiento y desafío entre las cenizas: Hugo y Laura se levantan con rabia luminosa sobre los restos calcinados del piano.'
    },
    13: {
        'file': 'scavengers_t13_no_hay_vuelta_atras.jpg',
        'caption': 'El pacto definitivo en el espigón: Hugo, Laura y Megan unidos frente al skyline dorado listos para marchar a la Torre de Cristal.'
    },
    14: {
        'file': 'scavengers_t14_la_marcha_de_los_invisibles.jpg',
        'caption': 'Miles de jóvenes y músicos rodeando pacíficamente el rascacielos corporativo con percusiones y banderas.'
    },
    15: {
        'file': 'scavengers_t15_la_grieta_en_el_algoritmo.jpg',
        'caption': 'Enfrentamiento en la cumbre: Megan emite la verdad desde el centro neurálgico de pantallas frente a Donald.'
    },
    16: {
        'file': 'scavengers_t16_la_caida_del_tiburon.jpg',
        'caption': 'Donald derrotado y solo en la planta 60 en penumbra mientras las cotizaciones bursátiles se tiñen de rojo sangre.'
    },
    17: {
        'file': 'scavengers_t17_fuego_y_sal.jpg',
        'caption': 'El abrazo triunfal y conmovedor entre Laura y Megan en la gran escalinata de la Torre de Cristal al atardecer.'
    },
    18: {
        'file': 'scavengers_t18_es_que_no_nos_ois.jpg',
        'caption': 'Gran concierto final en el muelle al atardecer: Hugo, Laura y Megan cantando de la mano ante la multitud, con Donald reconciliado en el centro del escenario entre las fuentes pirotecnicas.'
    }
}

tracks_data = [
    {
        'index': 0,
        'number': 0,
        'title': '00. Obertura — El Presagio («¿Es que no me oís?»)',
        'duration': '01:15',
        'act': 'Prólogo',
        'characters': 'Instrumental / Foley Escénico',
        'story': 'Noche cerrada en los muelles portuarios. La niebla marina cubre el agua mientras resuena la bocina grave de un carguero en la distancia y el repiqueteo solitario de las campanas de una boya meciéndose con el oleaje. De pronto, un acorde pedal grave y notas tenidas rompen la calma: un presagio musical oscuro y punzante que anticipa el leitmotiv de toda la obra («¿Es que no me oís?»).',
        'lyrics': '*(OBERTURA INSTRUMENTAL Y FOLEY ESCÉNICO)*\n\n[EFECTOS DE SONIDO]\n- Sirena de niebla lejana de barco mercante.\n- Campanas metálicas de boya marina mecida por las olas.\n- Sonido de oleaje chocando contra el muelle de adoquines mojados.\n\n[ENTRADA MUSICAL (10\")]:\n- Pedal de bajo grave sostenido con pulsación oscura (estilo \'Time\' / Pink Floyd).\n- Notas tenidas de sintetizador analógico y clavinet vintage con wah sutil.\n- Guitarra eléctrica de tono grave y saturación valvular crujiente.\n\n[DESARROLLO MELÓDICO (0:25 - 1:15)]:\n- Exposición solemne del leitmotiv melódico de la obra: la melodía que conecta el sueño roto de Hugo, la furia de Laura y el despertar de Megan.\n\n[LEMA CENTRAL QUE RESUENA EN EL AIRE]:\n«¿Es que no me oís?»',
        'file': 'T000_MIX final INTRO PORTADA con EFX MUSICAL.mp3',
        'image': 'Portada del musical FINAL.jpg',
        'imageCaption': 'SCAVENGERS — El Musical (A Rock Opera Musical · Live on Stage). Música, Letras y Libreto: Eduardo Ramírez de Cartagena. Laura y Megan frente al piano en llamas en los muelles.'
    }
]
for i, sc in enumerate(scenes):
    actual_idx = i + 1
    meta = SCENE_META[i]
    num = sc['number']
    title = meta['title']
    dur = sc.get('duration', meta['duration'])
    act = sc['act']
    chars = meta['characters']
    story = SCENE_STORIES[num].replace('> *', '').replace('*', '').strip()
    lyrics = clean_lyrics_for_stage(num, sc['script'])
    img_data = SCENE_IMAGES.get(num, None)
    
    tracks_data.append({
        'index': actual_idx,
        'number': num,
        'title': title,
        'duration': dur,
        'act': act,
        'characters': chars,
        'story': story,
        'lyrics': lyrics,
        'file': mp3_files[i],
        'image': img_data['file'] if img_data else None,
        'imageCaption': img_data['caption'] if img_data else None
    })

tracks_json = json.dumps(tracks_data, ensure_ascii=False)

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SCAVENGERS — Reproductor Continuo Oficial del Musical (19 Temas (Obertura + 18 Escenas))</title>
  <style>
    :root {{
      --bg: #090d16;
      --card-bg: #111827;
      --card-hover: #1f2937;
      --border: rgba(255, 255, 255, 0.1);
      --gold: #f59e0b;
      --cyan: #38bdf8;
      --pink: #f43f5e;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --accent: #2563eb;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      display: flex;
      flex-direction: column;
      height: 100vh;
      overflow: hidden;
    }}

    /* HEADER */
    header {{
      background: #0f172a;
      border-bottom: 1px solid var(--border);
      padding: 12px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-shrink: 0;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 14px;
    }}
    .badge-live {{
      background: #dc2626;
      color: #fff;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 4px;
      letter-spacing: 0.5px;
      text-transform: uppercase;
      animation: pulse 2s infinite;
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.6; }}
    }}
    .brand-titles h1 {{
      font-size: 18px;
      font-weight: 800;
      letter-spacing: 1px;
      color: var(--text);
    }}
    .brand-titles p {{
      font-size: 12px;
      color: var(--text-muted);
    }}
    .header-actions {{
      display: flex;
      gap: 12px;
      align-items: center;
    }}
    .btn-pill {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 6px 14px;
      border-radius: 20px;
      font-size: 13px;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s;
    }}
    .btn-pill:hover {{
      background: rgba(255, 255, 255, 0.16);
      border-color: var(--gold);
    }}

    /* MAIN CONTAINER: SIDEBAR + CONTENT */
    .app-main {{
      display: flex;
      flex: 1;
      overflow: hidden;
    }}

    /* SIDEBAR: TRACKLIST */
    .sidebar {{
      width: 380px;
      background: var(--card-bg);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
    }}
    .act-filters {{
      display: flex;
      padding: 10px;
      background: rgba(0, 0, 0, 0.3);
      border-bottom: 1px solid var(--border);
      gap: 6px;
    }}
    .filter-btn {{
      flex: 1;
      padding: 6px;
      font-size: 11px;
      font-weight: 700;
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-muted);
      border-radius: 6px;
      cursor: pointer;
      text-align: center;
      transition: all 0.2s;
    }}
    .filter-btn.active {{
      background: var(--gold);
      color: #000;
      border-color: var(--gold);
    }}
    .tracklist {{
      flex: 1;
      overflow-y: auto;
      padding: 8px;
    }}
    .track-item {{
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 12px;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.15s;
      margin-bottom: 4px;
      border: 1px solid transparent;
    }}
    .track-item:hover {{
      background: var(--card-hover);
    }}
    .track-item.active {{
      background: rgba(245, 158, 11, 0.15);
      border-color: rgba(245, 158, 11, 0.4);
    }}
    .track-num {{
      font-size: 13px;
      font-weight: 700;
      color: var(--text-muted);
      width: 24px;
      text-align: center;
    }}
    .track-item.active .track-num {{
      color: var(--gold);
    }}
    .track-info {{
      flex: 1;
      min-width: 0;
    }}
    .track-title {{
      font-size: 13px;
      font-weight: 600;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      color: var(--text);
    }}
    .track-item.active .track-title {{
      color: var(--gold);
    }}
    .track-sub {{
      font-size: 11px;
      color: var(--text-muted);
      display: flex;
      gap: 8px;
      margin-top: 2px;
    }}
    .track-dur {{
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }}

    /* MAIN VIEW: LYRICS & DRAMA */
    .content-panel {{
      flex: 1;
      display: flex;
      flex-direction: column;
      background: radial-gradient(circle at top right, rgba(37, 99, 235, 0.08), transparent 40%), var(--bg);
      overflow-y: auto;
      padding: 30px 50px;
    }}
    .scene-hero {{
      margin-bottom: 24px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 20px;
    }}
    .scene-act-tag {{
      display: inline-block;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: var(--gold);
      background: rgba(245, 158, 11, 0.1);
      padding: 4px 10px;
      border-radius: 4px;
      border: 1px solid rgba(245, 158, 11, 0.3);
      margin-bottom: 10px;
    }}
    .scene-main-title {{
      font-size: 28px;
      font-weight: 800;
      color: #fff;
      margin-bottom: 6px;
    }}
    .scene-meta-details {{
      font-size: 14px;
      color: var(--text-muted);
      display: flex;
      gap: 20px;
    }}
    .story-card {{
      background: rgba(30, 41, 59, 0.6);
      border-left: 3px solid var(--cyan);
      padding: 16px 20px;
      border-radius: 0 8px 8px 0;
      margin-bottom: 28px;
      font-size: 14.5px;
      line-height: 1.6;
      color: #cbd5e1;
      font-style: italic;
    }}
    .lyrics-view {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 28px 36px;
      max-width: 1050px;
      margin: 0 auto;
      width: 100%;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
      transition: max-width 0.3s ease;
    }}
    .lyrics-header-title {{
      font-size: 14px;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      color: var(--cyan);
      font-weight: 700;
      margin-bottom: 20px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 8px;
      display: flex;
      justify-content: space-between;
    }}
    .lyrics-layout {{
      display: flex;
      gap: 36px;
      align-items: flex-start;
    }}
    .lyrics-content {{
      flex: 1;
      min-width: 0;
      font-size: 16px;
      line-height: 1.8;
      white-space: pre-line;
      color: #e2e8f0;
      font-family: inherit;
    }}
    .lyrics-content strong {{
      color: var(--gold);
      display: inline-block;
      margin-top: 14px;
      margin-bottom: 4px;
      font-size: 15px;
      letter-spacing: 0.5px;
    }}
    .lyrics-content em {{
      color: #94a3b8;
      font-style: italic;
      font-size: 14px;
      display: block;
      margin: 8px 0;
    }}
    .scene-visual-col {{
      width: 380px;
      flex-shrink: 0;
      position: sticky;
      top: 20px;
    }}
    .scene-visual-card {{
      background: #0b1120;
      border: 1px solid rgba(245, 158, 11, 0.4);
      border-radius: 12px;
      overflow: hidden;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.7), 0 0 25px rgba(245, 158, 11, 0.15);
      transition: all 0.3s ease;
    }}
    .scene-visual-card:hover {{
      border-color: var(--gold);
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.85), 0 0 32px rgba(245, 158, 11, 0.25);
      transform: translateY(-2px);
    }}
    .visual-img-container {{
      position: relative;
      width: 100%;
      line-height: 0;
      overflow: hidden;
      background: #000;
    }}
    .visual-img-container img {{
      width: 100%;
      height: auto;
      display: block;
      transition: transform 0.4s ease;
    }}
    .scene-visual-card:hover .visual-img-container img {{
      transform: scale(1.03);
    }}
    .visual-overlay-badge {{
      display: none !important;
      position: absolute;
      top: 12px;
      right: 12px;
      background: rgba(15, 23, 42, 0.85);
      backdrop-filter: blur(6px);
      border: 1px solid rgba(245, 158, 11, 0.5);
      color: var(--gold);
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
      padding: 3px 9px;
      border-radius: 6px;
      line-height: normal;
    }}
    .visual-caption {{
      padding: 14px 16px;
      font-size: 13px;
      line-height: 1.5;
      color: #cbd5e1;
      background: #0f172a;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      font-style: italic;
    }}
    @media (max-width: 950px) {{
      .lyrics-layout {{
        flex-direction: column-reverse;
      }}
      .scene-visual-col {{
        width: 100%;
        position: static;
      }}
    }}

    /* BOTTOM DOCKED CONTROLLER BAR */
    .docked-player {{
      background: #0f172a;
      border-top: 1px solid var(--border);
      padding: 14px 28px;
      display: flex;
      align-items: center;
      gap: 24px;
      flex-shrink: 0;
      box-shadow: 0 -10px 25px rgba(0, 0, 0, 0.5);
    }}
    .now-playing {{
      width: 280px;
      display: flex;
      flex-direction: column;
    }}
    .now-title {{
      font-size: 14px;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      color: #fff;
    }}
    .now-artist {{
      font-size: 12px;
      color: var(--text-muted);
    }}
    .player-controls {{
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
      max-width: 650px;
    }}
    .button-row {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}
    .ctrl-btn {{
      background: none;
      border: none;
      color: var(--text);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 50%;
      transition: all 0.2s;
    }}
    .ctrl-btn:hover {{
      color: var(--gold);
    }}
    .btn-play {{
      width: 44px;
      height: 44px;
      background: var(--gold);
      color: #000;
    }}
    .btn-play:hover {{
      background: #d97706;
      color: #000;
      transform: scale(1.05);
    }}
    .progress-bar-container {{
      width: 100%;
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .time-stamp {{
      font-size: 11px;
      color: var(--text-muted);
      width: 42px;
      font-variant-numeric: tabular-nums;
    }}
    .time-stamp.right {{ text-align: right; }}
    .seeker {{
      flex: 1;
      -webkit-appearance: none;
      height: 6px;
      border-radius: 3px;
      background: rgba(255, 255, 255, 0.2);
      outline: none;
      cursor: pointer;
      transition: background 0.2s;
    }}
    .seeker::-webkit-slider-thumb {{
      -webkit-appearance: none;
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: var(--gold);
      cursor: pointer;
    }}
    .volume-zone {{
      width: 180px;
      display: flex;
      align-items: center;
      gap: 10px;
      justify-content: flex-end;
    }}
    .vol-slider {{
      width: 90px;
      -webkit-appearance: none;
      height: 4px;
      background: rgba(255, 255, 255, 0.2);
      border-radius: 2px;
      outline: none;
      cursor: pointer;
    }}
    .vol-slider::-webkit-slider-thumb {{
      -webkit-appearance: none;
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: var(--cyan);
    }}
    .continuous-badge {{
      background: rgba(16, 185, 129, 0.15);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.3);
      font-size: 11px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      gap: 4px;
    }}
  </style>
</head>
<body>

  <!-- HEADER -->
  <header>
    <div class="brand">
      <span class="badge-live">Audio Máster</span>
      <div class="brand-titles">
        <h1>SCAVENGERS — EL MUSICAL</h1>
        <p>A Rock Opera Musical · Live on Stage | Música, Letras y Libreto: Eduardo Ramírez de Cartagena | 19 Temas (Obertura + 18 Escenas)</p>
      </div>
    </div>
    <div class="header-actions">
      <div class="continuous-badge">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M12 4V1L8 5l4 4V6c3.31 0 6 2.69 6 6 0 1.01-.25 1.97-.7 2.8l1.46 1.46C19.54 15.03 20 13.57 20 12c0-4.42-3.58-8-8-8zm0 14c-3.31 0-6-2.69-6-6 0-1.01.25-1.97.7-2.8L5.24 7.74C4.46 8.97 4 10.43 4 12c0 4.42 3.58 8 8 8v3l4-4-4-4v3z"/></svg>
        Avance Automático Activado
      </div>
    </div>
  </header>

  <!-- APP MAIN -->
  <div class="app-main">
    
    <!-- SIDEBAR: TRACKLIST -->
    <div class="sidebar">
      <div class="act-filters">
        <button class="filter-btn active" onclick="filterAct(0)">Todos (19)</button>
        <button class="filter-btn" onclick="filterAct(1)">Acto I</button>
        <button class="filter-btn" onclick="filterAct(2)">Acto II</button>
        <button class="filter-btn" onclick="filterAct(3)">Acto III</button>
      </div>
      <div class="tracklist" id="tracklist-container">
        <!-- Rendered by JS -->
      </div>
    </div>

    <!-- CONTENT: LYRICS & SCENE -->
    <div class="content-panel" id="content-panel">
      <div class="scene-hero">
        <span class="scene-act-tag" id="view-act">ACTO I: LA SEMILLA Y EL FLECHAZO</span>
        <h2 class="scene-main-title" id="view-title">01. PRELUDIO: LA AUDICIÓN DE HUGO (15 AÑOS)</h2>
        <div class="scene-meta-details">
          <span>⏱️ Duración: <strong id="view-dur">01:18</strong></span>
          <span>👥 Personajes: <strong id="view-chars">Hugo y Tribunal Académico</strong></span>
        </div>
      </div>

      <div class="story-card" id="view-story">
        Cargando contexto teatral...
      </div>

      <div class="lyrics-view" id="lyrics-card">
        <div class="lyrics-header-title">
          <span>🎙️ Letra del Tema</span>
          <span style="font-size: 11px; color: var(--gold);">Voz en Directo / Scavengers</span>
        </div>
        <div class="lyrics-layout">
          <div class="lyrics-content" id="view-lyrics">
            Cargando letra...
          </div>
          <div class="scene-visual-col" id="view-visual-col" style="display: none;">
            <div class="scene-visual-card">
              <div class="visual-img-container">
                <img id="view-visual-img" src="" alt="Motivo Escénico">
              </div>
              <div class="visual-caption" id="view-visual-caption">
                Motivo escénico
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

  </div>

  <!-- DOCKED CONTROLLER BAR -->
  <div class="docked-player">
    <div class="now-playing">
      <div class="now-title" id="player-title">01. Preludio: La audición de Hugo</div>
      <div class="now-artist" id="player-artist">The Research Band · SCAVENGERS</div>
    </div>

    <div class="player-controls">
      <div class="button-row">
        <button class="ctrl-btn" onclick="prevTrack()" title="Anterior (Flecha Izq)">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M6 6h2v12H6zm3.5 6l8.5 6V6z"/></svg>
        </button>
        <button class="ctrl-btn btn-play" id="play-pause-btn" onclick="togglePlay()" title="Reproducir / Pausa (Espacio)">
          <svg width="24" height="24" id="play-icon" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>
        </button>
        <button class="ctrl-btn" onclick="nextTrack()" title="Siguiente (Flecha Der)">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/></svg>
        </button>
      </div>

      <div class="progress-bar-container">
        <span class="time-stamp" id="curr-time">00:00</span>
        <input type="range" class="seeker" id="seek-bar" value="0" min="0" max="100" step="0.1" oninput="onSeekInput()" onchange="onSeekChange()">
        <span class="time-stamp right" id="total-time">00:00</span>
      </div>
    </div>

    <div class="volume-zone">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" style="color: var(--text-muted);"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/></svg>
      <input type="range" class="vol-slider" id="vol-slider" min="0" max="1" step="0.05" value="0.9" oninput="onVolumeChange()">
    </div>
  </div>

  <audio id="audio-engine" preload="auto"></audio>

  <script>
    const tracks = {tracks_json};
    let currentIndex = 0;
    let isSeeking = false;
    let currentFilterAct = 0;

    const audio = document.getElementById('audio-engine');
    const playBtn = document.getElementById('play-pause-btn');
    const playIcon = document.getElementById('play-icon');
    const seekBar = document.getElementById('seek-bar');
    const currTime = document.getElementById('curr-time');
    const totalTime = document.getElementById('total-time');
    const volSlider = document.getElementById('vol-slider');

    // Init
    window.addEventListener('DOMContentLoaded', () => {{
      renderTracklist();
      loadTrack(0, false);
      audio.volume = 0.9;
    }});

    // Render Tracklist
    function renderTracklist() {{
      const container = document.getElementById('tracklist-container');
      container.innerHTML = '';

      tracks.forEach((t, idx) => {{
        if (currentFilterAct !== 0 && t.act !== currentFilterAct) return;

        const item = document.createElement('div');
        item.className = 'track-item' + (idx === currentIndex ? ' active' : '');
        item.id = 'track-item-' + idx;
        item.onclick = () => loadTrack(idx, true);

        item.innerHTML = `
          <div class="track-num">${{t.number < 10 ? '0' + t.number : t.number}}</div>
          <div class="track-info">
            <div class="track-title">${{t.title}}</div>
            <div class="track-sub">
              <span>Acto ${{t.act}}</span> • <span>${{t.characters.split(',')[0]}}</span>
            </div>
          </div>
          <div class="track-dur">${{t.duration}}</div>
        `;
        container.appendChild(item);
      }});
    }}

    function filterAct(actNum) {{
      currentFilterAct = actNum;
      document.querySelectorAll('.filter-btn').forEach((btn, i) => {{
        btn.classList.toggle('active', i === actNum);
      }});
      renderTracklist();
    }}

    // Load Track
    function loadTrack(index, autoPlay = true) {{
      currentIndex = index;
      const t = tracks[index];

      // Update audio source
      audio.src = './' + t.file;
      audio.load();

      // Update Player Dock
      document.getElementById('player-title').innerText = `${{t.number < 10 ? '0' + t.number : t.number}}. ${{t.title}}`;
      totalTime.innerText = t.duration;
      seekBar.value = 0;
      currTime.innerText = '00:00';

      // Update Main View
      const actNames = {{
        1: 'ACTO I: LA SEMILLA Y EL FLECHAZO',
        2: 'ACTO II: LA FRACTURA Y EL FUEGO',
        3: 'ACTO III: LA BATALLA DE LA CIUDAD Y EL DESPERTAR'
      }};
      document.getElementById('view-act').innerText = actNames[t.act];
      document.getElementById('view-title').innerText = `${{t.number}}. ${{t.title}}`;
      document.getElementById('view-dur').innerText = t.duration;
      document.getElementById('view-chars').innerText = t.characters;
      document.getElementById('view-story').innerText = t.story;
      document.getElementById('view-lyrics').innerHTML = formatLyrics(t.lyrics);

      // Visual Scene Card
      const visCol = document.getElementById('view-visual-col');
      const visImg = document.getElementById('view-visual-img');
      const visCap = document.getElementById('view-visual-caption');
      const lyricsCard = document.getElementById('lyrics-card');
      
      if (t.image) {{
        visImg.src = './' + t.image;
        visCap.innerText = t.imageCaption || `Escena ${{t.number}}: ${{t.title}}`;
        visCol.style.display = 'block';
        lyricsCard.style.maxWidth = '1050px';
      }} else {{
        visCol.style.display = 'none';
        visImg.src = '';
        lyricsCard.style.maxWidth = '800px';
      }}

      // Scroll content to top
      document.getElementById('content-panel').scrollTop = 0;

      // Update active in sidebar
      document.querySelectorAll('.track-item').forEach(el => el.classList.remove('active'));
      const activeEl = document.getElementById('track-item-' + index);
      if (activeEl) {{
        activeEl.classList.add('active');
        activeEl.scrollIntoView({{ block: 'nearest', behavior: 'smooth' }});
      }}

      if (autoPlay) {{
        audio.play().then(() => {{
          updatePlayIcon(true);
        }}).catch(err => {{
          console.warn('Playback waiting user interaction', err);
        }});
      }} else {{
        updatePlayIcon(false);
      }}
    }}

    function formatLyrics(raw) {{
      if (!raw) return '';
      // 1. Bold speakers like **HUGO:** to <strong>
      let res = raw.replace(/\\*\\*([^*]+)\\*\\*/g, '<strong>$1</strong>');
      // 2. Plain uppercase speakers like HUGO: or LAURA Y MEGAN: to <strong>
      res = res.replace(/(^|\\n)([A-ZÁÉÍÓÚÑ]{{2,}}(?:\\s+[A-ZÁÉÍÓÚÑ]{{2,}}|\\s+[yY&,]\\s+[A-ZÁÉÍÓÚÑ]{{2,}})*:)/g, '$1<strong>$2</strong>');
      // 3. Parentheses to italics
      res = res.replace(/\\*\\(([^)]+)\\)\\*/g, '<em>($1)</em>');
      res = res.replace(/(^|\\n)\\(([^)]+)\\)/g, '$1<em>($2)</em>');
      return res;
    }}

    // Toggle Play / Pause
    function togglePlay() {{
      if (audio.paused) {{
        audio.play();
        updatePlayIcon(true);
      }} else {{
        audio.pause();
        updatePlayIcon(false);
      }}
    }}

    function updatePlayIcon(isPlaying) {{
      if (isPlaying) {{
        playIcon.innerHTML = '<path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/>';
      }} else {{
        playIcon.innerHTML = '<path d="M8 5v14l11-7z"/>';
      }}
    }}

    // Next / Prev (Continuous Playback)
    function nextTrack() {{
      if (currentIndex < tracks.length - 1) {{
        loadTrack(currentIndex + 1, true);
      }} else {{
        // Loop back to track 1
        loadTrack(0, true);
      }}
    }}

    function prevTrack() {{
      if (audio.currentTime > 3) {{
        audio.currentTime = 0;
      }} else if (currentIndex > 0) {{
        loadTrack(currentIndex - 1, true);
      }}
    }}

    // Audio Events (Auto-Advance to next song)
    audio.addEventListener('ended', () => {{
      console.log('Track finished -> Auto-advancing to next track!');
      nextTrack();
    }});

    audio.addEventListener('timeupdate', () => {{
      if (!isSeeking && audio.duration) {{
        const progress = (audio.currentTime / audio.duration) * 100;
        seekBar.value = progress;
        currTime.innerText = formatTime(audio.currentTime);
      }}
    }});

    audio.addEventListener('loadedmetadata', () => {{
      if (audio.duration) {{
        totalTime.innerText = formatTime(audio.duration);
      }}
    }});

    function onSeekInput() {{
      isSeeking = true;
    }}

    function onSeekChange() {{
      if (audio.duration) {{
        audio.currentTime = (seekBar.value / 100) * audio.duration;
      }}
      isSeeking = false;
    }}

    function onVolumeChange() {{
      audio.volume = volSlider.value;
    }}

    function formatTime(sec) {{
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      return `${{m < 10 ? '0' + m : m}}:${{s < 10 ? '0' + s : s}}`;
    }}

    // Keyboard Shortcuts
    window.addEventListener('keydown', (e) => {{
      if (e.code === 'Space') {{
        e.preventDefault();
        togglePlay();
      }} else if (e.code === 'ArrowRight') {{
        if (e.shiftKey) {{
          nextTrack();
        }} else {{
          audio.currentTime = Math.min(audio.currentTime + 10, audio.duration || 0);
        }}
      }} else if (e.code === 'ArrowLeft') {{
        if (e.shiftKey) {{
          prevTrack();
        }} else {{
          audio.currentTime = Math.max(audio.currentTime - 10, 0);
        }}
      }}
    }});
  </script>
</body>
</html>
"""

# Write HTML file directly into MP3 folder
output_html = r'D:\RESCATE 2\VIDEO MUSICAL\Musical SCAVENGERS\MP3 musical\REPRODUCTOR_SCAVENGERS.html'
os.makedirs(os.path.dirname(output_html), exist_ok=True)
with open(output_html, 'w', encoding='utf-8') as f:
    f.write(HTML_CONTENT)

print(f"Generated Player HTML at: {output_html}")

# Create Desktop Shortcut .BAT files
bat_content = '@echo off\nstart "" "D:\\RESCATE 2\\VIDEO MUSICAL\\Musical SCAVENGERS\\MP3 musical\\REPRODUCTOR_SCAVENGERS.html"\nexit\n'
for desktop_bat in [
    r'C:\Users\Usuario\Desktop\ABRIR_REPRODUCTOR_SCAVENGERS.bat',
    r'C:\Users\Usuario\Desktop\LANZADORES\ABRIR_REPRODUCTOR_SCAVENGERS.bat',
    r'C:\Users\Usuario\Desktop\PROYECTO_SCAVENGERS\STUDIO RETOQUE\ABRIR_REPRODUCTOR_SCAVENGERS.bat'
]:
    try:
        os.makedirs(os.path.dirname(desktop_bat), exist_ok=True)
        with open(desktop_bat, 'w', encoding='utf-8') as f:
            f.write(bat_content)
        print(f"Created Desktop shortcut: {desktop_bat}")
    except Exception as e:
        print(f"Warning writing {desktop_bat}: {e}")

