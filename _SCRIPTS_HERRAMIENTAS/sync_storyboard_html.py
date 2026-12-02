# -*- coding: utf-8 -*-
import os
import json
import re

DIR_PATH = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(DIR_PATH)
JSON_PATH = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\PIZARRA_CREATIVA\scavengers_data.json'
STORYBOARD_HTML = os.path.join(PROJECT_ROOT, 'opera_rock_storyboard.html')

def update_storyboard():
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        scenes_data = json.load(f)
        
    with open(STORYBOARD_HTML, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # Bump storage key
    html = re.sub(r"const STORAGE_KEY = '[^']+';", "const STORAGE_KEY = 'scavengers_project_clean_v9';", html)
    
    # We want to keep the metadata (id, number, act, title, duration, bando, story, stylePrompt)
    # but replace script with sc['script']
    # Build updated project objects
    updated_project = []
    for sc in scenes_data:
        num = sc['number']
        raw_title = sc['title']
        clean_title = re.sub(r'^\d+\.\s*', '', raw_title).strip()
        act = sc.get('act', 1)
        duration = sc.get('duration', '04:00')
        desc = sc.get('desc', '')
        style = sc.get('stylePrompt', '')
        script = sc.get('script', '')
        
        bando = "crew"
        if num in [3, 4, 8, 16]:
            bando = "tech"
        elif num in [6, 10, 13, 14, 15, 17, 18]:
            bando = "both"
            
        updated_project.append({
            "id": f"scene-{num}",
            "number": num,
            "act": act,
            "title": clean_title,
            "duration": duration,
            "bando": bando,
            "story": desc,
            "script": script,
            "stylePrompt": style
        })
        
    # Format as JSON string indented
    json_str = json.dumps(updated_project, ensure_ascii=False, indent=6)
    
    # Find start and end of DEFAULT_PROJECT
    start_tag = "const DEFAULT_PROJECT = "
    start_idx = html.find(start_tag)
    end_tag = "let project = [];"
    end_idx = html.find(end_tag)
    
    if start_idx == -1 or end_idx == -1:
        print("ERROR: Could not find DEFAULT_PROJECT tags in HTML")
        return False
        
    new_html = html[:start_idx + len(start_tag)] + json_str + ";\n\n    " + html[end_idx:]
    
    with open(STORYBOARD_HTML, 'w', encoding='utf-8') as f:
        f.write(new_html)
        
    print(f"OK: Actualizado opera_rock_storyboard.html con las nuevas letras (STORAGE_KEY=v9)")
    return True

if __name__ == '__main__':
    update_storyboard()
