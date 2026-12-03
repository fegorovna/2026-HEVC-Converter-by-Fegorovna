# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Autor:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Datum:** 2. Dezember 2026  
**Oberflächensprachen (10):** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

Eine elegante, mehrsprachige GUI für die Stapel-Videokonvertierung nach **HEVC (H.265 / libx265)** auf Basis von FFmpeg. Speziell entwickelt für hochwertige Videoarchivierung, intelligente Bitratenberechnung und Container-Bereinigung.

### 🔥 Hauptfunktionen
* **Bitraten-Obergrenzen-Analyzer (BPP):** Berechnet automatisch das optimale Bitratenlimit basierend auf Auflösung, FPS und Farbtiefe (🟢 unter der Grenze / 🟡 optimal / 🔴 zu hoch).
* **10-Sekunden-Kalibrierungstest:** Kodiert einen 10-sekündigen Ausschnitt aus der Videomitte, um die endgültige Dateigröße auf **±5 % genau** vorherzusagen.
* **Container-Bereinigung (`Remux 1:1`):** Erkennt überflüssige Füll-Bytes (`padding`) in Dateien und remuxt sie in Sekunden ohne Neukodierung.
* **Intelligente Audioverarbeitung:** Erkennt verlustfreie Audiospuren (FLAC, TrueHD, DTS-HD MA) automatisch und erstellt zwei Spuren (`AAC 320k + Opus 256k`) bzw. eine `AAC 320k`-Spur für verlustbehaftete Quellen.
* **Deinterlacing & Upscaling:** Erkennt Interlaced-Material automatisch (`25i → 50p` via `bwdif`), stabilisiert CFR und bietet Schärfe- (`unsharp`) sowie Entrauschungs-Presets (`hqdn3d`) für alte DVDs/VHS.
* **Eigene Filterdatenbank (`filters_db.json`):** Integrierter Manager zum Speichern und Anwenden eigener FFmpeg-`-vf`-Filterketten mit einem Klick.
* **10 Sprachen im laufenden Betrieb:** Sofortiger Sprachwechsel der Oberfläche mit automatischer Speicherung.

### 🚀 Schnellstart
1. Videodateien oder einen ganzen Ordner laden (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB` usw.).
2. Bitrate (anhand der Obergrenzen-Anzeige), Preset (`slow`/`medium`) und Farbtiefe (`10-bit` für Archivierung empfohlen) wählen.
3. Auf **Auf Datei anwenden** (oder **Auf ALLE anwenden**) klicken.
4. Den **10-Sek.-Test** starten, um die Bildqualität zu prüfen und die Größenschätzung zu kalibrieren.
5. Gewünschte Dateien abhaken (`☑`) und auf **🚀 WARTESCHLANGE STARTEN** klicken.

### ⚙️ Standard-x265-Profil
Optimiert für maximalen Detailerhalt ohne künstliche Glättung (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) inklusive automatischer Farbraum-Kennzeichnung (`BT.709` / `BT.601`).

---

📖 **Vollständiges Benutzerhandbuch:** Siehe `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(im Release-Paket enthalten)*.
