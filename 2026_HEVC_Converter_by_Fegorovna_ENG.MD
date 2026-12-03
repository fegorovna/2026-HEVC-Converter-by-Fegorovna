# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)

**Executable:** `2026_HEVC_Converter_by_Fegorovna.exe`  
**Author:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)*  
**Last Updated:** December 2, 2026

> **An advanced Graphical User Interface (GUI)** built with Python and Tkinter for batch video transcoding into **HEVC (H.265)** via `libx265` and FFmpeg. Designed for creating high-quality archival copies, intelligent source analysis, and precise bitrate control.

---

## 📑 Table of Contents
- [🚀 Key Features](#-key-features)
- [🖥️ Interface Overview & Controls](#️-interface-overview--controls)
  - [1. Left Panel: File Queue](#1-left-panel-file-queue)
  - [2. Center Panel: Stream Passport](#2-center-panel-stream-passport)
  - [3. Right Panel: Encoding Settings](#3-right-panel-encoding-settings)
- [📖 Step-by-Step Workflow](#-step-by-step-workflow)
- [⚙️ Technical Parameters & Requirements](#️-technical-parameters--requirements)
- [💡 Recommended Presets & Tips](#-recommended-presets--tips)

---

## 🚀 Key Features

* **Intelligent Bitrate Analysis (Analyzer Ceiling):** Automatically calculates the maximum reasonable bitrate using the **BPP (Bits Per Pixel)** formula for the selected resolution and frame rate (`~0.40` BPP for 8-bit and `~0.45` BPP for 10-bit).
* **Container Cleanup (Remux 1:1):** Detects redundant data (`padding` / junk bytes) inside the container and remuxes the file in seconds with zero quality loss.
* **Flexible Quality Control:** Hybrid bitrate mode (CBR/VBR) with buffer control (`maxrate`, `bufsize`), `x265` speed presets, 8-bit and 10-bit color depth, plus built-in sharpening and denoising filters.
* **Smart Audio Processing:** Automatically detects lossless audio tracks (FLAC, TrueHD, DTS-HD MA) and generates optimal output streams.
* **FPS & Scan Type Management:** Auto-detects interlaced video and applies `bwdif` deinterlacing with frame-rate doubling (`25i → 50p`), alongside constant frame rate (CFR) stabilization.
* **FFmpeg Filter Database:** Built-in manager (`filters_db.json`) for storing and quickly applying custom `-vf` filter chains (cropping, color correction, deblocking).

---

## 🖥️ Interface Overview & Controls

The main window (`2026_HEVC_Converter_by_Fegorovna.exe`) is divided into **three workspace panels**:

### 1. Left Panel: File Queue
Manage your batch processing list:
* **`➕ Files` / `📁 Folder`** — Add individual video files or scan entire directories (supports `.mkv`, `.mp4`, `.avi`, `.m2ts`, `.vob`, etc.).
* **Double-click a row** — Toggles the `☑` checkbox (only checked files will be processed).
* **`✅ Check All for Queue` / `🗑 Remove` / `🧹 Clear`** — Bulk list management.

**Status Indicators:**

| Status | Meaning |
| :--- | :--- |
| **Awaiting Setup** | File added to the list, but encoding parameters have not been applied yet. |
| **Ready to Start** | Settings applied, file checked (`☑`), and ready for encoding. |
| **Processing X/Y** | Active encoding in progress. |
| **Done ✅** | Transcoding completed successfully. |

---

### 2. Center Panel: Stream Passport
Displays detailed technical metadata extracted via `ffprobe`:
* **Video Footprint:** Codec, resolution, FPS, scan type (progressive or interlaced), and color space.
* **Audio Streams:** Track details and automatic conversion recommendations.
* **⚠️ CONTAINER JUNK DETECTED:** Appears if the actual file size significantly exceeds the sum of its media streams.
  > **Fix:** Click **`🧹 Clean Container (remux 1:1)`** at the bottom of the right panel to strip empty padding without re-encoding.

---

### 3. Right Panel: Encoding Settings

#### 🎯 Bitrate & Ceiling Analyzer
The core optimization engine for balancing file size and visual fidelity:
* **🟢 BELOW CEILING:** Safe zone; high visual quality with great space savings.
* **🟡 AT CEILING:** Optimal balance between file size and fine detail retention.
* **🔴 ABOVE CEILING:** Overkill; file size increases without any noticeable improvement in quality.
* **Size Estimate:** Predicts the final file size and total disk space saved.

#### 📊 Presets & Color Depth
* **Preset:** Ranges from `slower` (best compression efficiency, slower encoding) to `fast` (faster encoding, slightly larger file). `slow` or `medium` is recommended for general use.
* **Bit Depth:**
  * `8-bit` — Standard compatibility for web playback and legacy devices.
  * `10-bit` — Essential for archival backups, HDR content, and eliminating color banding on smooth gradients.

#### 🎬 Resolution & Enhancement
* **Resolution:** Keep original dimensions or downscale/upscale (`4K`, `2K`, `1080p`, `720p`, `480p`) while preserving aspect ratio or forcing exact dimensions.
* **Enhancement Filters:**
  * **`✨ Soft Sharpen` (`unsharp`)** — Ideal when upscaling standard-definition DVDs to 1080p.
  * **`🧼 Light Denoise` (`hqdn3d`)** — Cleans up noisy VHS transfers and soft legacy AVI sources.

#### 🔊 Audio
* **Auto Mode:**
  * For **Lossless** sources (FLAC, TrueHD, DTS-HD MA), creates **2 tracks**: `AAC 320k` + `Opus 256k`.
  * For **Lossy** sources, creates **1 track**: `AAC 320k`.
* **Manual Mode:** Force `AAC`, `Opus`, `Both`, or strip audio completely.

#### 📚 Filter Database (`-vf`)
Clicking the book icon opens the `filters_db.json` editor, allowing you to pick pre-configured filter chains or save your own custom FFmpeg video filters.

---

## 📖 Step-by-Step Workflow

1. **Import Videos:** Click `➕ Files` or `📁 Folder` to load your media.
2. **Configure Settings:** Adjust parameters for the selected file and click **`💾 Apply to File`** (or **`📋 Apply to ALL`** for batch configuration).
3. **Run Calibration (Recommended):**
   * Click **`🎬 10-Sec Test (from middle)`**.
   * The app encodes a 10-second sample from the middle of the video and calibrates the final file size estimate to within **±5% accuracy**.
4. **Start the Queue:**
   * Ensure target files are checked (`☑`).
   * Optionally set a custom destination via **`📁 Output Folder`** (defaults to the source directory).
   * Click **`🚀 START QUEUE`**.
5. **Monitor Progress:** Track real-time frame progress, encoding speed, and warnings in the **FFmpeg Log** console. Full session logs are saved to `converter_log.txt`.

### 📂 Output Naming Convention
Encoded files are automatically named using the following template:
```text
[SourceName]_[Resolution]_[Bitrate]_[FPS]fps_HEVC.mp4
```
**Example:** `Movie_1080p_15M_23.98fps_HEVC.mp4`

---

## ⚙️ Technical Parameters & Requirements

### Default x265 Tuning Parameters
To preserve fine grain and prevent over-smoothing, the encoder uses the following default arguments:
```text
no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70
```
* `no-sao=1` — Disables Sample Adaptive Offset (SAO) smoothing to retain sharp textures and boost encoding speed.
* `deblock=-1,-1` — Lightens the deblocking filter to protect fine details.
* `aq-mode=2` — Adaptive Quantization for better bitrate allocation in dark and complex scenes.
* `psy-rd` / `psy-rdoq` — Psychovisual optimizations for sharper perceived detail.
* **Color Metadata:** `colorprim`, `transfer`, and `colormatrix` flags are tagged automatically (`BT.709` for HD, `BT.601` for SD).

### Dependencies (When Running from `.py` Source)
* **Python 3.x** with **Tkinter**.
* **`ffmpeg.exe` & `ffprobe.exe`** (placed in the root folder, a `bin/` subfolder, or system `PATH`).
* Manual launch command:
  ```bash
  python 2026.11.30_HEVC_CONVERTER_GUI.py
  ```

---

## 💡 Recommended Presets & Tips

* **4K Movies:** `25–40 Mbps` bitrate, `slow` preset, `10-bit` color depth.
* **1080p Archival Movies:** `slow` or `slower` preset, `10-bit`, bitrate in the green/yellow analyzer zone (`10–18 Mbps`).
* **TV Series (1080p):** `5–10 Mbps` is usually plenty with `medium` or `slow` preset.
* **Legacy DVDs & Interlaced Captures:** Upscale to `1080p` + **`✨ Soft Sharpen`**. If the Stream Passport indicates `interlaced` (`tff`/`bff`), make sure deinterlacing is enabled and the output FPS is doubled (`50p` or `60p`) to ensure smooth motion.
