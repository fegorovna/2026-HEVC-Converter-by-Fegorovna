# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Autor:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Fecha:** 2 de diciembre de 2026  
**Idiomas de la interfaz (10):** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

Una elegante interfaz gráfica multilingüe para la conversión de vídeo por lotes a **HEVC (H.265 / libx265)** impulsada por FFmpeg. Diseñada específicamente para el archivado de vídeo de alta calidad, el cálculo inteligente de bitrate y la limpieza de contenedores.

### 🔥 Características principales
* **Analizador de techo de bitrate (BPP):** Calcula automáticamente el límite óptimo de bitrate según la resolución, los FPS y la profundidad de color (🟢 bajo el techo / 🟡 óptimo / 🔴 exceso).
* **Prueba de calibración de 10 segundos:** Codifica una muestra de 10 segundos desde el centro del vídeo para predecir el tamaño final del archivo con una precisión de **±5 %**.
* **Limpieza de contenedor (`Remux 1:1`):** Detecta bytes de relleno innecesarios (`padding`) dentro de los archivos y los remuxea en segundos sin recodificar.
* **Gestión inteligente de audio:** Detecta automáticamente pistas de audio sin pérdida (FLAC, TrueHD, DTS-HD MA) y genera dos pistas (`AAC 320k + Opus 256k`), o una sola pista `AAC 320k` para fuentes con pérdida.
* **Desentrelazado y reescalado:** Detecta automáticamente vídeo entrelazado (`25i → 50p` mediante `bwdif`), estabiliza CFR e incluye preajustes de nitidez (`unsharp`) y reducción de ruido (`hqdn3d`) para DVD/VHS antiguos.
* **Base de filtros personalizados (`filters_db.json`):** Gestor integrado para guardar y aplicar cadenas `-vf` de FFmpeg personalizadas con un clic.
* **10 idiomas al instante:** Cambio inmediato del idioma de la interfaz con guardado automático de preferencias.

### 🚀 Inicio rápido
1. Añada archivos de vídeo o una carpeta completa (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB`, etc.).
2. Elija su bitrate (guiado por el indicador de techo), preajuste (`slow`/`medium`) y profundidad de color (`10-bit` recomendado para archivado).
3. Pulse **Aplicar al archivo** (o **Aplicar a TODOS**).
4. Ejecute la **Prueba 10 seg** para verificar la calidad visual y calibrar la estimación de tamaño.
5. Marque los archivos que desea codificar (`☑`) y pulse **🚀 INICIAR COLA**.

### ⚙️ Perfil x265 predeterminado
Ajustado para conservar el máximo detalle sin suavizado artificial (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) con etiquetado automático del espacio de color (`BT.709` / `BT.601`).

---

📖 **Guía completa del usuario:** Véase `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(incluida en el paquete)*.
