# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Auteur :** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Date :** 2 décembre 2026  
**Langues de l'interface (10) :** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

Une interface graphique multilingue élégante pour le réencodage vidéo par lots en **HEVC (H.265 / libx265)** propulsée par FFmpeg. Conçue spécialement pour l'archivage vidéo de haute qualité, le calcul intelligent du débit et le nettoyage des conteneurs.

### 🔥 Fonctionnalités clés
* **Analyseur de plafond de débit (BPP) :** Calcule automatiquement la limite optimale de débit selon la résolution, les FPS et la profondeur de couleur (🟢 sous le plafond / 🟡 optimal / 🔴 excès).
* **Test de calibration de 10 secondes :** Encode un extrait de 10 secondes depuis le milieu de la vidéo pour prédire la taille finale du fichier avec une précision de **±5 %**.
* **Nettoyage du conteneur (`Remux 1:1`) :** Détecte les données inutiles (`padding`) dans les fichiers et les remuxe en quelques secondes sans réencodage.
* **Gestion audio intelligente :** Détecte automatiquement les pistes sans perte (FLAC, TrueHD, DTS-HD MA) et crée deux pistes (`AAC 320k + Opus 256k`), ou une seule piste `AAC 320k` pour les sources avec perte.
* **Désentrelacement et mise à l'échelle :** Détecte automatiquement les vidéos entrelacées (`25i → 50p` via `bwdif`), stabilise le CFR et inclut des préréglages de netteté (`unsharp`) et de débruitage (`hqdn3d`) pour les anciens DVD/VHS.
* **Base de filtres personnalisés (`filters_db.json`) :** Gestionnaire intégré pour enregistrer et appliquer vos propres chaînes `-vf` FFmpeg en un clic.
* **10 langues à la volée :** Changement instantané de la langue de l'interface avec sauvegarde automatique.

### 🚀 Démarrage rapide
1. Ajoutez des fichiers vidéo ou un dossier entier (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB`, etc.).
2. Choisissez votre débit (guidé par l'indicateur de plafond), le préréglage (`slow`/`medium`) et la profondeur de couleur (`10-bit` recommandé pour l'archivage).
3. Cliquez sur **Appliquer au fichier** (ou **Appliquer à TOUS**).
4. Lancez le **Test 10 sec** pour vérifier la qualité visuelle et calibrer l'estimation de taille.
5. Cochez les fichiers à encoder (`☑`) et cliquez sur **🚀 LANCER LA FILE**.

### ⚙️ Profil x265 par défaut
Optimisé pour préserver les détails fins sans lissage artificiel (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) avec balisage automatique de l'espace colorimétrique (`BT.709` / `BT.601`).

---

📖 **Guide complet :** Voir `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(inclus dans l'archive)*.
