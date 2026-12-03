# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Author:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Date:** December 2, 2026  
**Interface Languages (10):** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

A sleek multilingual GUI batch video converter for **HEVC (H.265 / libx265)** powered by FFmpeg. Built specifically for high-quality video archiving, smart bitrate calculation, and stripping container bloat.

### 🔥 Key Highlights
* **Bitrate Ceiling Analyzer (BPP):** Automatically calculates the optimal bitrate limit based on resolution, FPS, and bit depth (🟢 below ceiling / 🟡 optimal / 🔴 overkill).
* **10-Second Calibration Test:** Encodes a 10-second sample from the middle of the video to predict the final output file size within **±5% accuracy**.
* **Container Cleanup (`Remux 1:1`):** Detects wasted padding bytes inside files and remuxes them in seconds without re-encoding.
* **Smart Audio Handling:** Auto-detects lossless audio (FLAC, TrueHD, DTS-HD MA) and outputs dual tracks (`AAC 320k + Opus 256k`), or a single `AAC 320k` track for lossy sources.
* **Deinterlace & Upscale:** Auto-detects interlaced footage (`25i → 50p` via `bwdif`), stabilizes CFR, and includes sharpening (`unsharp`) and denoising (`hqdn3d`) presets for old DVDs/VHS.
* **Custom Filter Database (`filters_db.json`):** Built-in manager to save and apply custom FFmpeg `-vf` chains with one click.
* **10 Languages On-the-Fly:** Instant UI language switching with automatic preference saving.

### 🚀 Quick Start
1. Load video files or an entire folder (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB`, etc.).
2. Pick your bitrate (guided by the Ceiling Indicator), preset (`slow`/`medium`), and bit depth (`10-bit` recommended for archiving).
3. Click **Apply to File** (or **Apply to ALL**).
4. Run the **10-Sec Test** to verify visual quality and calibrate the file size estimate.
5. Check the files you want to encode (`☑`) and hit **🚀 START QUEUE**.

### ⚙️ Default x265 Profile
Tuned for maximum detail retention and zero artificial smoothing (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) with automatic color space tagging (`BT.709` / `BT.601`).

---

📖 **Full User Guide:** See `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(included in the release package)*.