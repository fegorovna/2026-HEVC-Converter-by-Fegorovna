# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Autore:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Data:** 2 dicembre 2026  
**Lingue dell'interfaccia (10):** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

Un'elegante interfaccia grafica multilingue per la conversione video in batch in **HEVC (H.265 / libx265)** basata su FFmpeg. Progettata specificamente per l'archiviazione video di alta qualità, il calcolo intelligente del bitrate e la pulizia dei contenitori.

### 🔥 Caratteristiche principali
* **Analizzatore tetto del bitrate (BPP):** Calcola automaticamente il limite ottimale di bitrate in base a risoluzione, FPS e profondità di colore (🟢 sotto il tetto / 🟡 ottimale / 🔴 eccesso).
* **Test di calibrazione di 10 secondi:** Codifica un campione di 10 secondi dal centro del video per prevedere la dimensione finale del file con una precisione di **±5%**.
* **Pulizia contenitore (`Remux 1:1`):** Rileva byte di riempimento inutili (`padding`) nei file ed esegue il remux in pochi secondi senza ricodifica.
* **Gestione intelligente dell'audio:** Rileva automaticamente tracce audio lossless (FLAC, TrueHD, DTS-HD MA) e genera due tracce (`AAC 320k + Opus 256k`), oppure una singola traccia `AAC 320k` per sorgenti lossy.
* **Deinterlacciamento e Upscaling:** Rileva automaticamente filmati interlacciati (`25i → 50p` tramite `bwdif`), stabilizza il CFR e include preset di nitidezza (`unsharp`) e riduzione del rumore (`hqdn3d`) per vecchi DVD/VHS.
* **Database filtri personalizzati (`filters_db.json`):** Gestore integrato per salvare e applicare catene `-vf` FFmpeg personalizzate con un clic.
* **10 lingue al volo:** Cambio istantaneo della lingua dell'interfaccia con salvataggio automatico delle preferenze.

### 🚀 Avvio rapido
1. Carica file video o un'intera cartella (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB`, ecc.).
2. Scegli il bitrate (guidato dall'indicatore del tetto), il preset (`slow`/`medium`) e la profondità di colore (`10-bit` consigliato per l'archiviazione).
3. Clicca su **Applica al file** (o **Applica a TUTTI**).
4. Esegui il **Test 10 sec** per verificare la qualità visiva e calibrare la stima delle dimensioni.
5. Spunta i file da codificare (`☑`) e premi **🚀 AVVIA CODA**.

### ⚙️ Profilo x265 predefinito
Ottimizzato per la massima conservazione dei dettagli senza levigatura artificiale (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) con etichettatura automatica dello spazio colore (`BT.709` / `BT.601`).

---

📖 **Guida utente completa:** Vedi `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(inclusa nel pacchetto)*.
