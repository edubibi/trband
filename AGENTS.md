# AGENTS.md - Guía de Publicación de Lanzamientos en The Research Band (2026)

## 1. Estructura exacta de carpetas y archivos principales

```
/ (raíz del proyecto)
│
├─ index.html                     ← Página principal, contiene contadores y banners
├─ catalogo_showcase/
│   ├─ js/
│   │   ├─ catalog.js             ← Array `musicCatalog` con datos de cada lanzamiento
│   │   └─ player.js              ← Lógica del reproductor y actualización de UI
│   └─ (otros scripts auxiliares)
│
├─ assets/
│   ├─ img/                       ← Imágenes de portada, miniaturas y fondos
│   │   ├─ portada_*.jpg/.png     ← Portadas de álbumes y sencillos
│   │   └─ otros/                 ← Imágenes de apoyo (fondo, banners)
│   ├─ audio_unificado/           ← Archivos MP3 de audio (canciones, álbumes)
│   ├─ video/                     ← Videos (MP4) y sus carpetas organizadas
│   │   ├─ trband/                ← Videos oficiales de The Research Band
│   │   └─ otros/                 ← Otros videos (compressed, background)
│   └─ (otros assets según necesites)
│
├─ js/                            ← Scripts generales de la web (nav, modales, etc.)
├─ concurso/                      ← Material relacionado con concursos y votaciones
├─ DOCUMENTACION/                 ← Documentos de referencia (no usados en producción)
└─ (archivos de configuración, .gitignore, etc.)
```

### Campos clave en `catalog.js` (para referencia)

| Campo          | Descripción                                                                 |
|----------------|-----------------------------------------------------------------------------|
| `genre`        | Género musical (ej. Jazz, Pop, Rock)                                        |
| `mood`         | Estado de ánimo / calidad (ej. Premium, Zen)                                |
| `regDate`      | Fecha de registro (formato `YYYY/MM/DD`)                                    |
| `folders`      | Array con nombres de carpetas de álbum (ej. `["ALBUM_X"]`). Vacío = single. |
| `registered`   | `true` = lanzamiento disponible, `false` = en borrador / no publicado      |
| `mp3`          | Ruta al archivo MP3 (`assets/audio_unificado/...`)                           |
| `cover`        | Ruta a la portada (opcional) (`assets/img/...`)                             |
| `title`        | Título de la canción/álbum                                                   |
| `authors`      | Artista(s)                                                                    |
| `iswc`         | Código ISWC (opcional)                                                       |

---

## 2. Paso a paso para publicar un **nuevo single** (canción suelta)

1. **Preparar assets**  
   - **Audio**: Copia el archivo MP3 a `assets/audio_unificado/` (ej. `assets/audio_unificado/mi_nuevo_sin.mp3`).  
   - **Portada** (opcional): Añade la imagen a `assets/img/` con un nombre descriptivo (ej. `portada_mi_nuevo_sin.jpg`).  

2. **Editar `catalog.js`**  
   - Abre `catalogo_showcase/js/catalog.js` con un editor de texto.  
   - Al final del array `musicCatalog`, inserta un nuevo objeto con los campos obligatorios. Ejemplo:  

     ```js
     {
       "genre": "Pop",
       "mood": "Premium",
       "regDate": "2026/12/05",
       "folders": [],                         // vacío porque es un single
       "registered": true,
       "mp3": "assets/audio_unificado/mi_nuevo_sin.mp3",
       "authors": "Tu Nombre",
       "iswc": "TXXXXXXX",
       "title": "Mi Nuevo Single",
       "cover": "assets/img/portada_mi_nuevo_sin.jpg"
     },
     ```

   - Asegúrate de que `regDate` siga el formato `AAAA/MM/DD`.  
   - Si la canción pertenece a un álbum futuro, añade el nombre del álbum en `folders` (ej. `["ALBUM_Y"]`).  

3. **Actualizar contadores y banners**  
   - **Contador de álbumes** (línea 2040 en `index.html`): incrementa el número después de “Álbumes”.  
   - **Banners de novedad**: localiza la sección que muestra “Novedad / Estreno” (busca `<span>` con texto “NOVEDAD” o “ESTRENO”). Actualiza el texto si es necesario.  

4. **Verificación final**  
   - Confirma que la ruta del MP3 existe en `assets/audio_unificado/`.  
   - Verifica que la portada (si la hay) exista en `assets/img/`.  
   - Abre la web localmente y revisa que el nuevo single aparezca en la sección correspondiente (ej. “Novedad”).  

---

## 3. Paso a paso para publicar un **nuevo álbum** (colección de sencillos)

1. **Crear carpeta de álbum**  
   - Dentro de `assets/img/`, crea una subcarpeta con el nombre del álbum (ej. `assets/img/ALBUM_Y/`).  
   - Si deseas, coloca dentro las portadas de cada sencillo del álbum.  

2. **Añadir entrada al catálogo**  
   - En `catalog.js`, agrega una nueva fila con:  

     ```js
     {
       "genre": "Rock",
       "mood": "Premium",
       "regDate": "2026/12/05",
       "folders": ["ALBUM_Y"],               // nombre exacto de la carpeta del álbum
       "registered": true,
       "mp3": "assets/audio_unificado/album_y_mezcla.mp3", // opcional, puede ser un track representativo
       "authors": "Tu Nombre",
       "iswc": "TYYYYYY",
       "title": "Álbum Y",
       "cover": "assets/img/ALBUM_Y/portada_general.jpg"
     },
     ```

   - Si el álbum contiene varios sencillos, cada uno debe tener su propia entrada en el array (con su propio `mp3` y `cover`).  

3. **Actualizar contadores**  
   - **Contador de álbumes**: edita la línea 2040 en `index.html` y aumenta el número de “Álbumes”.  
   - **Contador de videoclips**: si el álbum incluye videoclips, actualiza el número después de “Videoclips”.  

4. **Verificación**  
   - Asegúrate de que todas las rutas (`mp3`, `cover`, carpetas de álbum) existan.  
   - Revisa que el álbum aparezca en la galería o en la sección de “Álbumes” del sitio.  

---

## 4. Paso a paso para publicar un **nuevo videoclip** (cambio de estado y enlace a YouTube/Vimeo)

1. **Subir el video**  
   - Coloca el archivo MP4 en una carpeta adecuada dentro de `assets/video/` (ej. `assets/video/trband/`).  
   - Si el video tiene una miniatura, añádela a `assets/img/` y usa esa ruta en el campo `cover` del catálogo (opcional).  

2. **Actualizar `catalog.js`** (si corresponde)  
   - Si el videoclip tiene una entrada en el catálogo (por ejemplo, para mostrarlo en la galería), añade o modifica la fila con:  

     ```js
     {
       "genre": "Video",
       "mood": "Premium",
       "regDate": "2026/12/05",
       "folders": [],                         // normalmente vacío
       "registered": true,
       "mp3": "assets/video/trband/mi_nuevo_vid.mp4", // ruta al video (puede ser un placeholder)
       "cover": "assets/img/portada_mi_nuevo_vid.jpg",
       "title": "Mi Nuevo Videoclip",
       "authors": "Tu Nombre"
     },
     ```

   - Si el videoclip **no** tiene entrada en el catálogo (solo se muestra en la página de “Videoclips”), omite este paso y procede al paso 3.  

3. **Cambiar el estado en la página**  
   - Busca en `index.html` la sección que muestra el videoclip con el texto “En edición / Próximamente”.  
   - Reemplaza ese texto por **“Publicado”** y añade el enlace correspondiente a YouTube o Vimeo. Ejemplo:  

     ```html
     <p>🚀 NUEVO VIDEOCLIP 2K · THE RESEARCH BAND</p>
     <a href="https://www.youtube.com/watch?v=XXXXXXX" target="_blank" style="color:#D4AF37;">Ver Videoclip en YouTube</a>
     ```

   - Si el videoclip está dentro de una “Fila de Videoclips Oficiales con Estreno 2026”, actualiza el comentario o el encabezado correspondiente.  

4. **Actualizar contadores**  
   - Incrementa el número de “Videoclips” en la línea 2040 (`Trilogía Musical 2026: X Álbumes · Y Videoclips`).  

5. **Verificación**  
   - Abre la página y confirma que el enlace a YouTube/Vimeo funciona y que el video se reproduce.  
   - Verifica que la miniatura (si existe) se muestra correctamente.  

---

## 5. Regla obligatoria de verificación final

> **Antes de considerar cualquier publicación como “terminada”, verifica que:**  
> 1. **Todas las rutas de imágenes (portadas, miniaturas) existan** en `assets/img/`.  
> 2. **Todas las rutas de audio (MP3) existan** en `assets/audio_unificado/`.  
> 3. **Todas las rutas de video (MP4) existan** en `assets/video/` o los enlaces a YouTube/Vimeo sean válidos.  
> 4. **Los contadores (álbumes y videoclips) en la página principal (`index.html`) reflejen los números reales** (línea 2040).  
> 5. **Los banners de “Novedad / Estreno” muestren la información correcta** y no contengan textos obsoletos.  
> 6. **El estado del lanzamiento en el catálogo (`registered: true`)** coincida con la visibilidad pública en la web.  

> **Si alguna de estas verificaciones falla, corrige el error antes de dar el trabajo por terminado.**  

---  

*Este documento está pensado para que, cada vez que necesites subir un nuevo cuadro (single, álbum o videoclip), sigas exactamente los mismos pasos y no tengas que volver a preguntar cómo se hace.*  

*¡Éxitos con la publicación!*