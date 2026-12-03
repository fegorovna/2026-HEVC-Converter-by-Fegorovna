<div align="center">
  <img src="2026_Fegorovna_Leo_800p.png" alt="Fegorovna aka Ilan Mask Logo" width="140" height="140">
  <h1>🎬 2026 HEVC Converter by Fegorovna</h1>
  <p><strong>Fegorovna aka Ilan Mask</strong> <em>(Audio Tools MusicBrainz & Discogs Data)</em></p>

  <p>
    <a href="https://github.com"><img src="https://shields.io" alt="Platform"></a>
    <a href="https://python.org"><img src="https://shields.io" alt="Python"></a>
    <a href="#-documentation--localization"><img src="https://shields.io" alt="Languages"></a>
    <a href="LICENSE.txt"><img src="https://shields.io" alt="License"></a>
  </p>

  <p><strong>Executable:</strong> <code>2026_HEVC_Converter_by_Fegorovna.exe</code> &nbsp;|&nbsp; <strong>Release Date:</strong> December 3, 2026</p>
</div>

> **A sleek, multilingual GUI batch video converter for HEVC (H.265 / libx265)** powered by FFmpeg. Engineered specifically for high-quality video archiving, intelligent BPP bitrate ceiling analysis, ±5% file size calibration, and lossless container junk cleanup.

---

## 🌐 Documentation & Localization

Choose your preferred language to read the guide and quick-start instructions:

| Language | Documentation |
| :--- | :--- |
| 🇬🇧 **English** *(Default)* | [**English Guide (`README.eng.md`)**](README.eng.md) |
| 🇷🇺 **Русский** | [**Русское руководство (`README.rus.md`)**](README.ru.md) |
| 🇫🇷 **Français** | [Guide Français (`README.fra.md`)](README.fra.md) |
| 🇩🇪 **Deutsch** | [Deutsche Anleitung (`README.deu.md`)](README.deu.md) |
| 🇪🇸 **Español** | [Guía en Español (`README.esp.md`)](README.esp.md) |
| 🇮🇹 **Italiano** | [Guida in Italiano (`README.ita.md`)](README.ita.md) |
| 🇵🇹 **Português** | [Guia em Português (`README.por.md`)](README.por.md) |
| 🇨🇳 **中文 (简体)** | [中文指南 (`README.chn.md`)](README.chn.md) |
| 🇯🇵 **日本語** | [日本語ガイド (`README.jpn.md`)](README.jpn.md) |
| 🇸🇦 **العربية** | [الدليل باللغة العربية (`README.ara.md`)](README.ara.md) |

---

## 🔥 Core Highlights

* **🎯 Bitrate Ceiling Analyzer (BPP):** Automatically calculates the optimal bitrate limit for your target resolution, FPS, and color depth (`~0.40` BPP for 8-bit / `~0.45` BPP for 10-bit) with instant visual feedback (`🟢 Below Ceiling` / `🟡 Optimal` / `🔴 Overkill`).
* **🎬 10-Second Calibration Test:** Encodes a 10-second sample from the middle of the video to calibrate the final output file size estimate within **±5% accuracy**.
* **🧹 Container Cleanup (`Remux 1:1`):** Detects wasted padding bytes inside containers and remuxes them in seconds without re-encoding.
* **🔊 Smart Audio Processing:** Automatically detects lossless audio tracks (`FLAC`, `TrueHD`, `DTS-HD MA`) and creates dual output tracks (`AAC 320k + Opus 256k`), or a single `AAC 320k` track for lossy sources.
* **🎞️ Auto Deinterlace & Upscale:** Detects interlaced footage (`25i → 50p` via `bwdif`), enforces CFR, and includes built-in sharpening (`unsharp`) and denoising (`hqdn3d`) presets for legacy DVDs/VHS.
* **📚 Custom Filter Database (`filters_db.json`):** Built-in manager to store and apply custom FFmpeg `-vf` chains with one click.
* **🌐 10 UI Languages On-the-Fly:** Switch languages anytime from the top bar — your preference is saved automatically.

---

## 📦 Release Package Contents

* `2026_HEVC_Converter_by_Fegorovna.exe` — Standalone Windows x64 executable (bundles `ffmpeg.exe` & `ffprobe.exe`).
* `README.MD` & `README.*.md` — Main project overview & localized documentation in 10 languages.
* `2026_Fegorovna_Leo_800p.png` — Official studio emblem.
* `LICENSE.txt` — MIT License & FFmpeg third-party notice.

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE.txt`](LICENSE.txt) for more information.  
*Powered by [FFmpeg](https://ffmpeg.org) & `libx265`.*
