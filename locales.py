# locales.py
# Локализация для 2026 HEVC Converter by Fegorovna (10 языков: RU, EN, FR, DE, ES, IT, ZH, JA, PT, AR)

LANGUAGES = {
    "en": "🇬🇧 English",
    "ru": "🇷🇺 Русский",
    "fr": "🇫🇷 Français",
    "de": "🇩🇪 Deutsch",
    "es": "🇪🇸 Español",
    "it": "🇮🇹 Italiano",
    "zh": "🇨🇳 中文 (简体)",
    "ja": "🇯🇵 日本語",
    "pt": "🇵🇹 Português",
    "ar": "🇸🇦 العربية"
}

LANG_NAMES_TO_CODE = {v: k for k, v in LANGUAGES.items()}

TRANSLATIONS = {
    "app_title": {
        "ru": "2026 HEVC Converter — by Fegorovna (Битрейт-only + Анализатор потолка)",
        "en": "2026 HEVC Converter — by Fegorovna (Bitrate-Only + Ceiling Analyzer)",
        "fr": "2026 HEVC Converter — par Fegorovna (Débit fixe + Analyseur de plafond)",
        "de": "2026 HEVC Converter — von Fegorovna (Bitrate-Only + Ceiling-Analyzer)",
        "es": "2026 HEVC Converter — por Fegorovna (Solo Bitrate + Analizador de techo)",
        "it": "2026 HEVC Converter — di Fegorovna (Solo Bitrate + Analizzatore tetto)",
        "zh": "2026 HEVC Converter — by Fegorovna (固定码率 + 码率上限分析器)",
        "ja": "2026 HEVC Converter — by Fegorovna (ビットレート指定 + 上限アナライザー)",
        "pt": "2026 HEVC Converter — por Fegorovna (Apenas Bitrate + Analisador de teto)",
        "ar": "2026 HEVC Converter — by Fegorovna (معدل البت + محلل السقف)"
    },
    "mbps_unit": {
        "ru": "Мбит/с", "en": "Mbps", "fr": "Mbit/s", "de": "Mbit/s", "es": "Mbps",
        "it": "Mbps", "zh": "Mbps", "ja": "Mbps", "pt": "Mbps", "ar": "Mbps"
    },
    "mb_unit": {
        "ru": "МБ", "en": "MB", "fr": "Mo", "de": "MB", "es": "MB",
        "it": "MB", "zh": "MB", "ja": "MB", "pt": "MB", "ar": "MB"
    },
    "sec_unit": {
        "ru": "сек", "en": "sec", "fr": "s", "de": "Sek.", "es": "seg",
        "it": "sec", "zh": "秒", "ja": "秒", "pt": "seg", "ar": "ثانية"
    },
    "min_short": {
        "ru": "м", "en": "m", "fr": "m", "de": "m", "es": "m",
        "it": "m", "zh": "分", "ja": "分", "pt": "m", "ar": "د"
    },
    "sec_short": {
        "ru": "с", "en": "s", "fr": "s", "de": "s", "es": "s",
        "it": "s", "zh": "秒", "ja": "秒", "pt": "s", "ar": "ث"
    },
    "bpp_unit": {
        "ru": "бит/пиксель", "en": "BPP", "fr": "bits/pixel", "de": "Bit/Pixel", "es": "bits/píxel",
        "it": "bit/pixel", "zh": "BPP", "ja": "BPP", "pt": "bits/pixel", "ar": "BPP"
    },
    "evr_uncal": {
        "ru": "±15% (эвристика)", "en": "±15% (heuristic)", "fr": "±15% (heuristique)",
        "de": "±15% (Heuristik)", "es": "±15% (heurística)", "it": "±15% (euristica)",
        "zh": "±15% (估算)", "ja": "±15% (推定)", "pt": "±15% (heurística)", "ar": "±15% (تقديري)"
    },
    "evr_cal": {
        "ru": "±5% (калибровка)", "en": "±5% (calibrated)", "fr": "±5% (calibré)",
        "de": "±5% (kalibriert)", "es": "±5% (calibrado)", "it": "±5% (calibrato)",
        "zh": "±5% (已校准)", "ja": "±5% (較正済)", "pt": "±5% (calibrado)", "ar": "±5% (معاير)"
    },

    # Разрешения (индексы 0..3)
    "res_0": {
        "ru": "Оригинальное соотношение сторон (Исходное разрешение)",
        "en": "Original Aspect Ratio (Source Resolution)",
        "fr": "Format d'image d'origine (Résolution source)",
        "de": "Original-Seitenverhältnis (Quellauflösung)",
        "es": "Relación de aspecto original (Resolución de origen)",
        "it": "Proporzioni originali (Risoluzione sorgente)",
        "zh": "原始宽高比 (源分辨率)",
        "ja": "元のアスペクト比 (ソース解像度)",
        "pt": "Proporção original (Resolução de origem)",
        "ar": "نسبة العرض الأصلية (الدقة المصدر)"
    },
    "res_1": {
        "ru": "Оригинальное соотношение сторон -> 2160p (4K по высоте)",
        "en": "Original Aspect Ratio -> 2160p (4K height)",
        "fr": "Format d'origine -> 2160p (Hauteur 4K)",
        "de": "Original-Seitenverhältnis -> 2160p (4K Höhe)",
        "es": "Relación original -> 2160p (Altura 4K)",
        "it": "Proporzioni originali -> 2160p (Altezza 4K)",
        "zh": "原始宽高比 -> 2160p (4K 高度)",
        "ja": "元のアスペクト比 -> 2160p (4K 高さ)",
        "pt": "Proporção original -> 2160p (Altura 4K)",
        "ar": "نسبة العرض الأصلية -> 2160p (ارتفاع 4K)"
    },
    "res_2": {
        "ru": "Оригинальное соотношение сторон -> 1440p (2K по высоте)",
        "en": "Original Aspect Ratio -> 1440p (2K height)",
        "fr": "Format d'origine -> 1440p (Hauteur 2K)",
        "de": "Original-Seitenverhältnis -> 1440p (2K Höhe)",
        "es": "Relación original -> 1440p (Altura 2K)",
        "it": "Proporzioni originali -> 1440p (Altezza 2K)",
        "zh": "原始宽高比 -> 1440p (2K 高度)",
        "ja": "元のアスペクト比 -> 1440p (2K 高さ)",
        "pt": "Proporção original -> 1440p (Altura 2K)",
        "ar": "نسبة العرض الأصلية -> 1440p (ارتفاع 2K)"
    },
    "res_3": {
        "ru": "Оригинальное соотношение сторон -> 1080p (FullHD по высоте)",
        "en": "Original Aspect Ratio -> 1080p (FullHD height)",
        "fr": "Format d'origine -> 1080p (Hauteur FullHD)",
        "de": "Original-Seitenverhältnis -> 1080p (FullHD Höhe)",
        "es": "Relación original -> 1080p (Altura FullHD)",
        "it": "Proporzioni originali -> 1080p (Altezza FullHD)",
        "zh": "原始宽高比 -> 1080p (FullHD 高度)",
        "ja": "元のアスペクト比 -> 1080p (FullHD 高さ)",
        "pt": "Proporção original -> 1080p (Altura FullHD)",
        "ar": "نسبة العرض الأصلية -> 1080p (ارتفاع FullHD)"
    },
    "res_4": {
        "ru": "Оригинальное соотношение сторон -> 720p (HD по высоте)",
        "en": "Original Aspect Ratio -> 720p (HD height)",
        "fr": "Format d'origine -> 720p (Hauteur HD)",
        "de": "Original-Seitenverhältnis -> 720p (HD Höhe)",
        "es": "Relación original -> 720p (Altura HD)",
        "it": "Proporzioni originali -> 720p (Altezza HD)",
        "zh": "原始宽高比 -> 720p (HD 高度)",
        "ja": "元のアスペクト比 -> 720p (HD 高さ)",
        "pt": "Proporção original -> 720p (Altura HD)",
        "ar": "نسبة العرض الأصلية -> 720p (ارتفاع HD)"
    },
    "res_5": {
        "ru": "Оригинальное соотношение сторон -> 480p (SD по высоте)",
        "en": "Original Aspect Ratio -> 480p (SD height)",
        "fr": "Format d'origine -> 480p (Hauteur SD)",
        "de": "Original-Seitenverhältnis -> 480p (SD Höhe)",
        "es": "Relación original -> 480p (Altura SD)",
        "it": "Proporzioni originali -> 480p (Altezza SD)",
        "zh": "原始宽高比 -> 480p (SD 高度)",
        "ja": "元のアスペクト比 -> 480p (SD 高さ)",
        "pt": "Proporção original -> 480p (Altura SD)",
        "ar": "نسبة العرض الأصلية -> 480p (ارتفاع SD)"
    },
    "res_6": {
        "ru": "3840x2160 (Вписать в 4K, ориг. пропорции)",
        "en": "3840x2160 (Fit in 4K, keep aspect)",
        "fr": "3840x2160 (Ajuster en 4K, garder le ratio)",
        "de": "3840x2160 (In 4K einpassen, Seitenverhältnis behalten)",
        "es": "3840x2160 (Ajustar a 4K, mantener aspecto)",
        "it": "3840x2160 (Adatta a 4K, mantieni proporzioni)",
        "zh": "3840x2160 (适应 4K，保持宽高比)",
        "ja": "3840x2160 (4K枠内に収める・比率維持)",
        "pt": "3840x2160 (Ajustar em 4K, manter proporção)",
        "ar": "3840x2160 (ملاءمة 4K، الحفاظ على النسبة)"
    },
    "res_7": {
        "ru": "1920x1080 (Вписать в FullHD, ориг. пропорции)",
        "en": "1920x1080 (Fit in FullHD, keep aspect)",
        "fr": "1920x1080 (Ajuster en FullHD, garder le ratio)",
        "de": "1920x1080 (In FullHD einpassen, Seitenverhältnis behalten)",
        "es": "1920x1080 (Ajustar a FullHD, mantener aspecto)",
        "it": "1920x1080 (Adatta a FullHD, mantieni proporzioni)",
        "zh": "1920x1080 (适应 FullHD，保持宽高比)",
        "ja": "1920x1080 (FullHD枠内に収める・比率維持)",
        "pt": "1920x1080 (Ajustar em FullHD, manter proporção)",
        "ar": "1920x1080 (ملاءمة FullHD، الحفاظ على النسبة)"
    },
    "res_8": {
        "ru": "1280x720 (Вписать в HD, ориг. пропорции)",
        "en": "1280x720 (Fit in HD, keep aspect)",
        "fr": "1280x720 (Ajuster en HD, garder le ratio)",
        "de": "1280x720 (In HD einpassen, Seitenverhältnis behalten)",
        "es": "1280x720 (Ajustar a HD, mantener aspecto)",
        "it": "1280x720 (Adatta a HD, mantieni proporzioni)",
        "zh": "1280x720 (适应 HD，保持宽高比)",
        "ja": "1280x720 (HD枠内に収める・比率維持)",
        "pt": "1280x720 (Ajustar em HD, manter proporção)",
        "ar": "1280x720 (ملاءمة HD، الحفاظ على النسبة)"
    },

    # Улучшение (индексы 0..3)
    "enh_0": {
        "ru": "Без доп. обработки (Оригинал)",
        "en": "No extra processing (Original)",
        "fr": "Sans traitement supplémentaire (Original)",
        "de": "Keine zusätzliche Bearbeitung (Original)",
        "es": "Sin procesamiento adicional (Original)",
        "it": "Nessuna elaborazione extra (Originale)",
        "zh": "无额外处理 (原始)",
        "ja": "追加処理なし (オリジナル)",
        "pt": "Sem processamento extra (Original)",
        "ar": "بدون معالجة إضافية (الأصل)"
    },
    "enh_1": {
        "ru": "✨ Мягкая резкость (Рекомендуется при апскейле в 1080p)",
        "en": "✨ Soft Sharpen (Recommended for 1080p upscale)",
        "fr": "✨ Netteté douce (Recommandé pour l'upscale 1080p)",
        "de": "✨ Sanfte Schärfe (Empfohlen für 1080p-Upscale)",
        "es": "✨ Nitidez suave (Recomendado para reescalado a 1080p)",
        "it": "✨ Nitidezza morbida (Consigliato per upscale 1080p)",
        "zh": "✨ 柔和锐化 (推荐用于 1080p 放大)",
        "ja": "✨ ソフトシャープ (1080pアップスケール推奨)",
        "pt": "✨ Nitidez suave (Recomendado para upscale 1080p)",
        "ar": "✨ حدة ناعمة (موصى به للترقية إلى 1080p)"
    },
    "enh_2": {
        "ru": "🔍 Средняя резкость (Для мыльных 576p / DVD)",
        "en": "🔍 Medium Sharpen (For soft 576p / DVD)",
        "fr": "🔍 Netteté moyenne (Pour 576p flou / DVD)",
        "de": "🔍 Mittlere Schärfe (Für weiches 576p / DVD)",
        "es": "🔍 Nitidez media (Para 576p borroso / DVD)",
        "it": "🔍 Nitidezza media (Per 576p sfocato / DVD)",
        "zh": "🔍 中度锐化 (适用于模糊的 576p / DVD)",
        "ja": "🔍 ミディアムシャープ (ぼやけた 576p / DVD用)",
        "pt": "🔍 Nitidez média (Para 576p suave / DVD)",
        "ar": "🔍 حدة متوسطة (لـ 576p / DVD)"
    },
    "enh_3": {
        "ru": "🧼 Легкий шумодав + резкость (Старые VHS / AVI)",
        "en": "🧼 Light Denoise + Sharpen (Old VHS / AVI)",
        "fr": "🧼 Débruitage léger + netteté (Vieux VHS / AVI)",
        "de": "🧼 Leichtes Entrauschen + Schärfe (Alte VHS / AVI)",
        "es": "🧼 Reducción de ruido ligera + nitidez (VHS / AVI antiguos)",
        "it": "🧼 Riduzione rumore leggera + nitidezza (Vecchi VHS / AVI)",
        "zh": "🧼 轻度降噪 + 锐化 (老旧 VHS / AVI)",
        "ja": "🧼 軽度ノイズ除去 + シャープ (古い VHS / AVI)",
        "pt": "🧼 Redução de ruído leve + nitidez (VHS / AVI antigos)",
        "ar": "🧼 تقليل ضوضاء خفيف + حدة (VHS / AVI قديم)"
    },

    # Верхняя панель и статусная строка
    "btn_add_files": {
        "ru": "➕ Файлы", "en": "➕ Files", "fr": "➕ Fichiers", "de": "➕ Dateien", "es": "➕ Archivos",
        "it": "➕ File", "zh": "➕ 添加文件", "ja": "➕ ファイル", "pt": "➕ Arquivos", "ar": "➕ ملفات"
    },
    "btn_add_folder": {
        "ru": "📁 Папка", "en": "📁 Folder", "fr": "📁 Dossier", "de": "📁 Ordner", "es": "📁 Carpeta",
        "it": "📁 Cartella", "zh": "📁 添加文件夹", "ja": "📁 フォルダ", "pt": "📁 Pasta", "ar": "📁 مجلد"
    },
    "btn_del": {
        "ru": "🗑 Удалить", "en": "🗑 Remove", "fr": "🗑 Supprimer", "de": "🗑 Entfernen", "es": "🗑 Eliminar",
        "it": "🗑 Rimuovi", "zh": "🗑 移除", "ja": "🗑 削除", "pt": "🗑 Remover", "ar": "🗑 حذف"
    },
    "btn_clear": {
        "ru": "🧹 Очистить", "en": "🧹 Clear", "fr": "🧹 Vider", "de": "🧹 Leeren", "es": "🧹 Limpiar",
        "it": "🧹 Svuota", "zh": "🧹 清空", "ja": "🧹 クリア", "pt": "🧹 Limpar", "ar": "🧹 مسح"
    },
    "btn_approve_all": {
        "ru": "✅ Отметить все в очередь", "en": "✅ Check All for Queue", "fr": "✅ Tout cocher",
        "de": "✅ Alle auswählen", "es": "✅ Marcar todo", "it": "✅ Seleziona tutto",
        "zh": "✅ 全部加入队列", "ja": "✅ すべて選択", "pt": "✅ Marcar todos", "ar": "✅ تحديد الكل"
    },
    "btn_start": {
        "ru": "🚀 ЗАПУСТИТЬ ОЧЕРЕДЬ", "en": "🚀 START QUEUE", "fr": "🚀 LANCER LA FILE",
        "de": "🚀 WARTESCHLANGE STARTEN", "es": "🚀 INICIAR COLA", "it": "🚀 AVVIA CODA",
        "zh": "🚀 开始队列", "ja": "🚀 キュー開始", "pt": "🚀 INICIAR FILA", "ar": "🚀 بدء القائمة"
    },
    "btn_stop": {
        "ru": "⏹ Остановить", "en": "⏹ Stop", "fr": "⏹ Arrêter", "de": "⏹ Stoppen", "es": "⏹ Detener",
        "it": "⏹ Ferma", "zh": "⏹ 停止", "ja": "⏹ 停止", "pt": "⏹ Parar", "ar": "⏹ إيقاف"
    },
    "lbl_lang": {
        "ru": "🌐 Язык:", "en": "🌐 Language:", "fr": "🌐 Langue:", "de": "🌐 Sprache:", "es": "🌐 Idioma:",
        "it": "🌐 Lingua:", "zh": "🌐 语言:", "ja": "🌐 言語:", "pt": "🌐 Idioma:", "ar": "🌐 اللغة:"
    },
    "st_ready_init": {
        "ru": "Готов: добавьте файлы, выберите битрейт и нажмите «Применить».",
        "en": "Ready: add files, select bitrate and click «Apply».",
        "fr": "Prêt : ajoutez des fichiers, choisissez le débit et cliquez sur «Appliquer».",
        "de": "Bereit: Dateien hinzufügen, Bitrate wählen und «Anwenden» klicken.",
        "es": "Listo: añada archivos, elija el bitrate y pulse «Aplicar».",
        "it": "Pronto: aggiungi file, scegli il bitrate e clicca «Applica».",
        "zh": "就绪：添加文件，选择码率并点击“应用”。",
        "ja": "準備完了：ファイルを追加し、ビットレートを選択して「適用」をクリックしてください。",
        "pt": "Pronto: adicione arquivos, escolha o bitrate e clique em «Aplicar».",
        "ar": "جاهز: أضف الملفات، اختر معدل البت واضغط «تطبيق»."
    },
    "frame_queue": {
        "ru": "1. Очередь (2x клик — вкл/выкл)",
        "en": "1. Queue (2x click — toggle)",
        "fr": "1. File d'attente (2x clic — activer/désactiver)",
        "de": "1. Warteschlange (Doppelklick — ein/aus)",
        "es": "1. Cola (doble clic — activar/desactivar)",
        "it": "1. Coda (doppio clic — attiva/disattiva)",
        "zh": "1. 队列 (双击切换勾选)",
        "ja": "1. キュー (ダブルクリックで切替)",
        "pt": "1. Fila (clique duplo — alternar)",
        "ar": "1. قائمة الانتظار (نقر مزدوج للتبديل)"
    },
    "col_q": {"ru": "Оч.", "en": "Q", "fr": "File", "de": "W.", "es": "Cola", "it": "Coda", "zh": "选", "ja": "選", "pt": "Fila", "ar": "تحديد"},
    "col_f": {"ru": "Файл", "en": "File", "fr": "Fichier", "de": "Datei", "es": "Archivo", "it": "File", "zh": "文件", "ja": "ファイル", "pt": "Arquivo", "ar": "ملف"},
    "col_t": {"ru": "Режим", "en": "Mode", "fr": "Mode", "de": "Modus", "es": "Modo", "it": "Modalità", "zh": "模式", "ja": "モード", "pt": "Modo", "ar": "وضع"},
    "col_est": {"ru": "Прогноз", "en": "Estimate", "fr": "Est.", "de": "Schätz.", "es": "Est.", "it": "Stima", "zh": "预估", "ja": "予測", "pt": "Est.", "ar": "تقدير"},
    "col_s": {"ru": "Статус", "en": "Status", "fr": "Statut", "de": "Status", "es": "Estado", "it": "Stato", "zh": "状态", "ja": "状態", "pt": "Status", "ar": "حالة"},
    "frame_passport": {
        "ru": "2. Паспорт потока (ffprobe)",
        "en": "2. Stream Passport (ffprobe)",
        "fr": "2. Passeport du flux (ffprobe)",
        "de": "2. Stream-Pass (ffprobe)",
        "es": "2. Pasaporte del flujo (ffprobe)",
        "it": "2. Passaporto flusso (ffprobe)",
        "zh": "2. 媒体流信息 (ffprobe)",
        "ja": "2. ストリーム情報 (ffprobe)",
        "pt": "2. Passaporte do fluxo (ffprobe)",
        "ar": "2. جواز التدفق (ffprobe)"
    },
    "btn_copy_ai": {
        "ru": "📋 Скопировать отчет для ИИ",
        "en": "📋 Copy Report for AI",
        "fr": "📋 Copier le rapport pour l'IA",
        "de": "📋 Bericht für KI kopieren",
        "es": "📋 Copiar informe para IA",
        "it": "📋 Copia report per IA",
        "zh": "📋 复制报告给 AI",
        "ja": "📋 AI用レポートをコピー",
        "pt": "📋 Copiar relatório para IA",
        "ar": "📋 نسخ التقرير للذكاء الاصطناعي"
    },
    "frame_settings": {
        "ru": "3. Настройки кодирования",
        "en": "3. Encoding Settings",
        "fr": "3. Paramètres d'encodage",
        "de": "3. Kodierungseinstellungen",
        "es": "3. Ajustes de codificación",
        "it": "3. Impostazioni codifica",
        "zh": "3. 编码设置",
        "ja": "3. エンコード設定",
        "pt": "3. Configurações de codificação",
        "ar": "3. إعدادات الترميز"
    },
    "lbl_outdir": {
        "ru": "📁 Папка:", "en": "📁 Folder:", "fr": "📁 Dossier :", "de": "📁 Ordner:", "es": "📁 Carpeta:",
        "it": "📁 Cartella:", "zh": "📁 输出目录:", "ja": "📁 出力先:", "pt": "📁 Pasta:", "ar": "📁 المجلد:"
    },
    "btn_browse": {
        "ru": "Обзор…", "en": "Browse…", "fr": "Parcourir…", "de": "Durchsuchen…", "es": "Examinar…",
        "it": "Sfoglia…", "zh": "浏览…", "ja": "参照…", "pt": "Procurar…", "ar": "تصفح…"
    },
    "analyzer_empty": {
        "ru": "Добавьте файл — покажу потолок битрейта.",
        "en": "Add a file — I will show the bitrate ceiling.",
        "fr": "Ajoutez un fichier — j'afficherai le plafond de débit.",
        "de": "Datei hinzufügen — Bitraten-Obergrenze wird angezeigt.",
        "es": "Añada un archivo — mostraré el techo de bitrate.",
        "it": "Aggiungi un file — mostrerò il tetto del bitrate.",
        "zh": "添加文件以显示推荐码率上限。",
        "ja": "ファイルを追加するとビットレート上限を表示します。",
        "pt": "Adicione um arquivo — mostrarei o teto de bitrate.",
        "ar": "أضف ملفاً لعرض سقف معدل البت."
    },
    "lbl_bitrate": {
        "ru": "🎯 БИТРЕЙТ (или введите свой):", "en": "🎯 BITRATE (or type custom):", "fr": "🎯 DÉBIT (ou saisie libre) :",
        "de": "🎯 BITRATE (oder Wert eingeben):", "es": "🎯 BITRATE (o escribir valor):", "it": "🎯 BITRATE (o inserisci valore):",
        "zh": "🎯 码率 (或手动输入):", "ja": "🎯 ビットレート (手入力可):", "pt": "🎯 BITRATE (ou digite o valor):",
        "ar": "🎯 معدل البت (أو أدخل يدوياً):"
    },
    "lbl_forecast": {
        "ru": "📊 Прогноз:", "en": "📊 Estimate:", "fr": "📊 Estimation :", "de": "📊 Prognose:", "es": "📊 Estimación:",
        "it": "📊 Stima:", "zh": "📊 大小预估:", "ja": "📊 サイズ予測:", "pt": "📊 Estimativa:", "ar": "📊 التقدير:"
    },
    "prof_desc_empty": {
        "ru": "Выберите файл и битрейт.",
        "en": "Select a file and bitrate.",
        "fr": "Sélectionnez un fichier et un débit.",
        "de": "Datei und Bitrate auswählen.",
        "es": "Seleccione un archivo y bitrate.",
        "it": "Seleziona un file e un bitrate.",
        "zh": "请选择文件和码率。",
        "ja": "ファイルとビットレートを選択してください。",
        "pt": "Selecione um arquivo e bitrate.",
        "ar": "اختر ملفاً ومعدل بت."
    },
    "lbl_tpl_name": {
        "ru": "Имя шаблона:", "en": "Profile Name:", "fr": "Nom du profil :", "de": "Profilname:", "es": "Nombre de plantilla:",
        "it": "Nome profilo:", "zh": "配置名称:", "ja": "プロファイル名:", "pt": "Nome do perfil:", "ar": "اسم القالب:"
    },
    "lbl_filters": {
        "ru": "Фильтры (-vf):", "en": "Filters (-vf):", "fr": "Filtres (-vf) :", "de": "Filter (-vf):", "es": "Filtros (-vf):",
        "it": "Filtri (-vf):", "zh": "滤镜 (-vf):", "ja": "フィルター (-vf):", "pt": "Filtros (-vf):", "ar": "الفلاتر (-vf):"
    },
    "lbl_bit_depth": {
        "ru": "Битность цвета:", "en": "Color Depth:", "fr": "Profondeur couleur :", "de": "Farbtiefe:", "es": "Profundidad de color:",
        "it": "Profondità colore:", "zh": "色深:", "ja": "色深度:", "pt": "Profundidade de cor:", "ar": "عمق اللون:"
    },
    "lbl_audio": {
        "ru": "Звук:", "en": "Audio:", "fr": "Audio :", "de": "Audio:", "es": "Audio:",
        "it": "Audio:", "zh": "音频:", "ja": "音声:", "pt": "Áudio:", "ar": "الصوت:"
    },
    "lbl_resolution": {
        "ru": "Разрешение / Соотношение:",
        "en": "Resolution / Aspect Ratio:",
        "fr": "Résolution / Format d'image :",
        "de": "Auflösung / Seitenverhältnis:",
        "es": "Resolución / Relación de aspecto:",
        "it": "Risoluzione / Proporzioni:",
        "zh": "分辨率 / 宽高比:",
        "ja": "解像度 / アスペクト比:",
        "pt": "Resolução / Proporção:",
        "ar": "الدقة / نسبة العرض:"
    },
    "lbl_enhance": {
        "ru": "Улучшение:", "en": "Enhancement:", "fr": "Amélioration :", "de": "Verbesserung:", "es": "Mejora:",
        "it": "Miglioramento:", "zh": "画质增强:", "ja": "画質補正:", "pt": "Aprimoramento:", "ar": "تحسين:"
    },
    "btn_apply_cur": {
        "ru": "💾 Применить к файлу", "en": "💾 Apply to File", "fr": "💾 Appliquer au fichier",
        "de": "💾 Auf Datei anwenden", "es": "💾 Aplicar al archivo", "it": "💾 Applica al file",
        "zh": "💾 应用到当前文件", "ja": "💾 このファイルに適用", "pt": "💾 Aplicar ao arquivo", "ar": "💾 تطبيق على الملف"
    },
    "btn_apply_all": {
        "ru": "📋 Применить ко ВСЕМ", "en": "📋 Apply to ALL", "fr": "📋 Appliquer à TOUS",
        "de": "📋 Auf ALLE anwenden", "es": "📋 Aplicar a TODOS", "it": "📋 Applica a TUTTI",
        "zh": "📋 应用到全部", "ja": "📋 すべてに適用", "pt": "📋 Aplicar a TODOS", "ar": "📋 تطبيق على الكل"
    },
    "btn_test_10s": {
        "ru": "🎬 Тест 10 сек (из середины)", "en": "🎬 10-Sec Test (middle)", "fr": "🎬 Test 10 sec (milieu)",
        "de": "🎬 10-Sek.-Test (Mitte)", "es": "🎬 Prueba 10 seg (centro)", "it": "🎬 Test 10 sec (metà)",
        "zh": "🎬 10秒测试 (取自中间)", "ja": "🎬 10秒テスト (中央から)", "pt": "🎬 Teste 10 seg (meio)", "ar": "🎬 اختبار 10 ثوانٍ (من المنتصف)"
    },
    "btn_clean_cont": {
        "ru": "🧹 Очистить контейнер (remux 1:1)", "en": "🧹 Clean Container (remux 1:1)", "fr": "🧹 Nettoyer le conteneur (remux 1:1)",
        "de": "🧹 Container bereinigen (Remux 1:1)", "es": "🧹 Limpiar contenedor (remux 1:1)", "it": "🧹 Pulisci contenitore (remux 1:1)",
        "zh": "🧹 清理容器垃圾 (无损重封装 1:1)", "ja": "🧹 コンテナ掃除 (無劣化リマックス 1:1)", "pt": "🧹 Limpar contêiner (remux 1:1)", "ar": "🧹 تنظيف الحاوية (إعادة تجميع 1:1)"
    },
    "lbl_ffmpeg_log": {
        "ru": "Журнал FFmpeg:", "en": "FFmpeg Log:", "fr": "Journal FFmpeg :", "de": "FFmpeg-Protokoll:", "es": "Registro FFmpeg:",
        "it": "Log FFmpeg:", "zh": "FFmpeg 日志:", "ja": "FFmpeg ログ:", "pt": "Log do FFmpeg:", "ar": "سجل FFmpeg:"
    },
    # Статусы и динамические сообщения
    "src_wait": {"ru": "⏳ Выбор", "en": "⏳ Setup", "fr": "⏳ Choix", "de": "⏳ Wahl", "es": "⏳ Elegir", "it": "⏳ Scelta", "zh": "⏳ 待设", "ja": "⏳ 未設定", "pt": "⏳ Escolha", "ar": "⏳ إعداد"},
    "src_bitrate": {"ru": "🎯 Битрейт", "en": "🎯 Bitrate", "fr": "🎯 Débit", "de": "🎯 Bitrate", "es": "🎯 Bitrate", "it": "🎯 Bitrate", "zh": "🎯 码率", "ja": "🎯 固定", "pt": "🎯 Bitrate", "ar": "🎯 بت"},
    "st_wait": {"ru": "Ожидает выбора", "en": "Awaiting Setup", "fr": "En attente", "de": "Wartet auf Setup", "es": "Esperando ajustes", "it": "In attesa", "zh": "等待设置", "ja": "設定待ち", "pt": "Aguardando", "ar": "بانتظار الإعداد"},
    "st_ready": {"ru": "Готов к старту", "en": "Ready to Start", "fr": "Prêt à démarrer", "de": "Startbereit", "es": "Listo para iniciar", "it": "Pronto", "zh": "准备就绪", "ja": "準備完了", "pt": "Pronto", "ar": "جاهز للبدء"},
    "st_test": {"ru": "Тест 10с", "en": "10s Test", "fr": "Test 10s", "de": "10s-Test", "es": "Test 10s", "it": "Test 10s", "zh": "10秒测试", "ja": "10秒テスト", "pt": "Teste 10s", "ar": "اختبار 10ث"},
    "st_running": {"ru": "Идёт", "en": "Running", "fr": "En cours", "de": "Läuft", "es": "En curso", "it": "In corso", "zh": "进行中", "ja": "実行中", "pt": "Rodando", "ar": "قيد التنفيذ"},
    "st_aborted": {"ru": "Прервано", "en": "Aborted", "fr": "Interrompu", "de": "Abgebrochen", "es": "Interrumpido", "it": "Interrotto", "zh": "已中止", "ja": "中断", "pt": "Interrompido", "ar": "تم الإلغاء"},
    "st_test_ok": {"ru": "Тест ✔", "en": "Test ✔", "fr": "Test ✔", "de": "Test ✔", "es": "Test ✔", "it": "Test ✔", "zh": "测试 ✔", "ja": "テスト ✔", "pt": "Teste ✔", "ar": "اختبار ✔"},
    "st_done": {"ru": "Готово ✅", "en": "Done ✅", "fr": "Terminé ✅", "de": "Fertig ✅", "es": "Listo ✅", "it": "Completato ✅", "zh": "完成 ✅", "ja": "完了 ✅", "pt": "Concluído ✅", "ar": "تم ✅"},
    "st_error": {"ru": "Ошибка", "en": "Error", "fr": "Erreur", "de": "Fehler", "es": "Error", "it": "Errore", "zh": "错误", "ja": "エラー", "pt": "Erro", "ar": "خطأ"},
    "st_analyzing": {"ru": "Анализ потоков...", "en": "Analyzing streams...", "fr": "Analyse des flux...", "de": "Streams werden analysiert...", "es": "Analizando flujos...", "it": "Analisi flussi...", "zh": "正在分析媒体流...", "ja": "ストリーム解析中...", "pt": "Analisando fluxos...", "ar": "جاري تحليل التدفقات..."},
    "st_loaded": {
        "ru": "Загружено: {n}. Выберите битрейт и нажмите «Применить».",
        "en": "Loaded: {n}. Select bitrate and click «Apply».",
        "fr": "Chargés : {n}. Choisissez le débit et cliquez sur «Appliquer».",
        "de": "Geladen: {n}. Bitrate wählen und «Anwenden» klicken.",
        "es": "Cargados: {n}. Elija bitrate y pulse «Aplicar».",
        "it": "Caricati: {n}. Scegli bitrate e clicca «Applica».",
        "zh": "已加载: {n}。请选择码率并点击“应用”。",
        "ja": "読込完了: {n}。ビットレートを選択して「適用」をクリック。",
        "pt": "Carregados: {n}. Escolha o bitrate e clique em «Aplicar».",
        "ar": "تم التحميل: {n}. اختر معدل البت واضغط «تطبيق»."
    },
    "st_applied_all": {
        "ru": "Настройки применены ко всем ({n} шт.).",
        "en": "Settings applied to all ({n} files).",
        "fr": "Paramètres appliqués à tous ({n} fichiers).",
        "de": "Einstellungen auf alle ({n} Dateien) angewendet.",
        "es": "Ajustes aplicados a todos ({n} archivos).",
        "it": "Impostazioni applicate a tutti ({n} file).",
        "zh": "设置已应用到全部 ({n} 个文件)。",
        "ja": "すべてのファイル ({n} 件) に設定を適用しました。",
        "pt": "Configurações aplicadas a todos ({n} arquivos).",
        "ar": "تم تطبيق الإعدادات على الكل ({n} ملفات)."
    },
    "st_copied": {"ru": "Отчет скопирован!", "en": "Report copied!", "fr": "Rapport copié !", "de": "Bericht kopiert!", "es": "¡Informe copiado!", "it": "Report copiato!", "zh": "报告已复制！", "ja": "レポートをコピーしました！", "pt": "Relatório copiado!", "ar": "تم نسخ التقرير!"},
    "st_finished": {"ru": "Готово.", "en": "Finished.", "fr": "Terminé.", "de": "Fertig.", "es": "Finalizado.", "it": "Finito.", "zh": "全部完成。", "ja": "処理完了。", "pt": "Concluído.", "ar": "انتهى."},
    "junk_short": {"ru": "⚠️ мусор", "en": "⚠️ junk", "fr": "⚠️ inutile", "de": "⚠️ Müll", "es": "⚠️ basura", "it": "⚠️ extra", "zh": "⚠️ 冗余", "ja": "⚠️ ゴミ", "pt": "⚠️ lixo", "ar": "⚠️ زائد"},

    # Анализатор и прогноз
    "ceil_calc_err": {"ru": "не удалось посчитать", "en": "calculation failed", "fr": "échec du calcul", "de": "Berechnung fehlgeschlagen", "es": "error de cálculo", "it": "calcolo fallito", "zh": "无法计算", "ja": "計算失敗", "pt": "falha no cálculo", "ar": "فشل الحساب"},
    "ceil_src": {"ru": "исходник", "en": "source", "fr": "source", "de": "Quelle", "es": "origen", "it": "sorgente", "zh": "源文件", "ja": "ソース", "pt": "origem", "ar": "المصدر"},
    "ceil_no_br": {"ru": "⚪ Битрейт не задан", "en": "⚪ Bitrate not set", "fr": "⚪ Débit non défini", "de": "⚪ Bitrate nicht festgelegt", "es": "⚪ Bitrate no definido", "it": "⚪ Bitrate non impostato", "zh": "⚪ 未设置码率", "ja": "⚪ ビットレート未設定", "pt": "⚪ Bitrate não definido", "ar": "⚪ لم يحدد معدل البت"},
    "ceil_below": {"ru": "🟢 НИЖЕ ПОТОЛКА", "en": "🟢 BELOW CEILING", "fr": "🟢 SOUS LE PLAFOND", "de": "🟢 UNTER DER GRENZE", "es": "🟢 BAJO EL TECHO", "it": "🟢 SOTTO IL TETTO", "zh": "🟢 低于上限 (推荐)", "ja": "🟢 上限以下 (安全)", "pt": "🟢 ABAIXO DO TETO", "ar": "🟢 تحت السقف (آمن)"},
    "ceil_opt": {"ru": "🟡 НА ПОТОЛКЕ — оптимум", "en": "🟡 AT CEILING — optimal", "fr": "🟡 AU PLAFOND — optimal", "de": "🟡 AN DER GRENZE — optimal", "es": "🟡 EN EL TECHO — óptimo", "it": "🟡 AL TETTO — ottimale", "zh": "🟡 接近上限 — 最佳平衡", "ja": "🟡 上限付近 — 最適", "pt": "🟡 NO TETO — ideal", "ar": "🟡 عند السقف — مثالي"},
    "ceil_over": {"ru": "🔴 ВЫШЕ ПОТОЛКА НА {over}% — ПЕРЕБОР", "en": "🔴 ABOVE CEILING BY {over}% — OVERKILL", "fr": "🔴 AU-DESSUS DU PLAFOND DE {over}% — EXCÈS", "de": "🔴 ÜBER DER GRENZE UM {over}% — ZU HOCH", "es": "🔴 SOBRE EL TECHO EN {over}% — EXCESO", "it": "🔴 SOPRA IL TETTO DEL {over}% — ECCESSO", "zh": "🔴 超出上限 {over}% — 码率过高", "ja": "🔴 上限を {over}% 超過 — 過剰", "pt": "🔴 ACIMA DO TETO EM {over}% — EXCESSO", "ar": "🔴 أعلى من السقف بنسبة {over}% — مبالغ فيه"},
    "ceil_line1": {"ru": "🎯 Потолок для {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "en": "🎯 Ceiling for {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "fr": "🎯 Plafond pour {w}×{h} @ {fps} fps ({bit}) : {ceil} {u}", "de": "🎯 Obergrenze für {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "es": "🎯 Techo para {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "it": "🎯 Tetto per {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "zh": "🎯 {w}×{h} @ {fps} fps ({bit}) 码率上限: {ceil} {u}", "ja": "🎯 {w}×{h} @ {fps} fps ({bit}) の上限: {ceil} {u}", "pt": "🎯 Teto para {w}×{h} @ {fps} fps ({bit}): {ceil} {u}", "ar": "🎯 السقف لـ {w}×{h} @ {fps} fps ({bit}): {ceil} {u}"},
    "ceil_line2": {"ru": "   Формула: {reason}", "en": "   Formula: {reason}", "fr": "   Formule : {reason}", "de": "   Formel: {reason}", "es": "   Fórmula: {reason}", "it": "   Formula: {reason}", "zh": "   计算依据: {reason}", "ja": "   計算式: {reason}", "pt": "   Fórmula: {reason}", "ar": "   المعادلة: {reason}"},
    "ceil_line3": {"ru": "📌 Сейчас выбрано: {cur} {u}  {status}", "en": "📌 Selected now: {cur} {u}  {status}", "fr": "📌 Sélectionné : {cur} {u}  {status}", "de": "📌 Aktuell gewählt: {cur} {u}  {status}", "es": "📌 Seleccionado: {cur} {u}  {status}", "it": "📌 Selezionato: {cur} {u}  {status}", "zh": "📌 当前选择: {cur} {u}  {status}", "ja": "📌 現在の選択: {cur} {u}  {status}", "pt": "📌 Selecionado: {cur} {u}  {status}", "ar": "📌 المحدد حالياً: {cur} {u}  {status}"},
    "ceil_line4": {"ru": "   Исходник: ~{orig} {u} видео", "en": "   Source: ~{orig} {u} video", "fr": "   Source : ~{orig} {u} vidéo", "de": "   Quelle: ~{orig} {u} Video", "es": "   Origen: ~{orig} {u} vídeo", "it": "   Sorgente: ~{orig} {u} video", "pt": "   Origem: ~{orig} {u} vídeo", "zh": "   源视频码率: ~{orig} {u}", "ja": "   ソース映像: ~{orig} {u}", "ar": "   المصدر: ~{orig} {u} فيديو"},
    "est_cal_tag": {"ru": " 🎯 калибр.", "en": " 🎯 calibr.", "fr": " 🎯 calibr.", "de": " 🎯 kalibr.", "es": " 🎯 calibr.", "it": " 🎯 calibr.", "zh": " 🎯 已校准", "ja": " 🎯 較正済", "pt": " 🎯 calibr.", "ar": " 🎯 معاير"},
    "est_line2": {
        "ru": "   Было: {orig} {u} → экономия ~{saved} {u} | сжатие ~{ratio}x",
        "en": "   Was: {orig} {u} → saved ~{saved} {u} | ratio ~{ratio}x",
        "fr": "   Avant : {orig} {u} → économie ~{saved} {u} | ratio ~{ratio}x",
        "de": "   Vorher: {orig} {u} → gespart ~{saved} {u} | Faktor ~{ratio}x",
        "es": "   Antes: {orig} {u} → ahorro ~{saved} {u} | ratio ~{ratio}x",
        "it": "   Prima: {orig} {u} → risparmio ~{saved} {u} | rapporto ~{ratio}x",
        "zh": "   原大小: {orig} {u} → 节省 ~{saved} {u} | 压缩比 ~{ratio}x",
        "ja": "   元サイズ: {orig} {u} → 節約 ~{saved} {u} | 圧縮率 ~{ratio}x",
        "pt": "   Antes: {orig} {u} → economia ~{saved} {u} | taxa ~{ratio}x",
        "ar": "   الأصل: {orig} {u} → توفير ~{saved} {u} | الضغط ~{ratio}x"
    },
    "est_hint": {
        "ru": "\n   💡 Тест 10 сек → ±5%", "en": "\n   💡 10-Sec Test → ±5%", "fr": "\n   💡 Test 10 sec → ±5%",
        "de": "\n   💡 10-Sek.-Test → ±5%", "es": "\n   💡 Prueba 10 seg → ±5%", "it": "\n   💡 Test 10 sec → ±5%",
        "zh": "\n   💡 10秒测试 → 精度 ±5%", "ja": "\n   💡 10秒テスト → 精度 ±5%", "pt": "\n   💡 Teste 10 seg → ±5%", "ar": "\n   💡 اختبار 10ث ← دقة ±5%"
    },

    # Диалоги и окна
    "dlg_outdir": {"ru": "Куда сохранять готовые файлы?", "en": "Select output folder", "fr": "Dossier de destination", "de": "Zielordner auswählen", "es": "Seleccionar carpeta de salida", "it": "Seleziona cartella di destinazione", "zh": "选择输出文件夹", "ja": "出力先フォルダを選択", "pt": "Selecionar pasta de saída", "ar": "اختر مجلد الحفظ"},
    "dlg_video_files": {"ru": "Видео", "en": "Video files", "fr": "Vidéos", "de": "Videodateien", "es": "Vídeos", "it": "File video", "zh": "视频文件", "ja": "動画ファイル", "pt": "Arquivos de vídeo", "ar": "ملفات الفيديو"},
    "dlg_all_files": {"ru": "Все", "en": "All files", "fr": "Tous les fichiers", "de": "Alle Dateien", "es": "Todos los archivos", "it": "Tutti i file", "zh": "所有文件", "ja": "すべてのファイル", "pt": "Todos os arquivos", "ar": "كل الملفات"},
    "dlg_clean_title": {"ru": "Очистка", "en": "Cleanup", "fr": "Nettoyage", "de": "Bereinigung", "es": "Limpieza", "it": "Pulizia", "zh": "清理容器", "ja": "コンテナ掃除", "pt": "Limpeza", "ar": "تنظيف"},
    "dlg_no_junk": {"ru": "Мусора не обнаружено.", "en": "No container junk detected.", "fr": "Aucun déchet détecté.", "de": "Kein Container-Müll gefunden.", "es": "No se detectó basura.", "it": "Nessun dato superfluo rilevato.", "zh": "未检测到冗余数据。", "ja": "不要なデータは見つかりませんでした。", "ar": "لم يتم العثور على بيانات زائدة."},
    "dlg_clean_ask": {
        "ru": "Мусора: {mb} МБ. Пересобрать в MKV без перекодирования?",
        "en": "Junk: {mb} MB. Remux to MKV without re-encoding?",
        "fr": "Données inutiles : {mb} Mo. Remuxer en MKV sans réencodage ?",
        "de": "Müll: {mb} MB. Ohne Neukodierung in MKV remuxen?",
        "es": "Basura: {mb} MB. ¿Remuxear a MKV sin recodificar?",
        "it": "Extra: {mb} MB. Eseguire remux in MKV senza ricodifica?",
        "zh": "冗余数据: {mb} MB。是否无损重封装为 MKV？",
        "ja": "不要データ: {mb} MB。再エンコードなしでMKVにリマックスしますか？",
        "pt": "Lixo: {mb} MB. Fazer remux para MKV sem recodificar?",
        "ar": "بيانات زائدة: {mb} ميجابايت. إعادة تجميع إلى MKV بدون إعادة ترميز؟"
    },
    "st_remuxing": {"ru": "Пересборка {f}...", "en": "Remuxing {f}...", "fr": "Remuxage de {f}...", "de": "Remuxen von {f}...", "es": "Remuxeando {f}...", "it": "Remux di {f}...", "zh": "正在重封装 {f}...", "ja": "{f} をリマックス中...", "pt": "Fazendo remux de {f}...", "ar": "جاري إعادة تجميع {f}..."},
    "dlg_done_title": {"ru": "Готово", "en": "Done", "fr": "Terminé", "de": "Fertig", "es": "Listo", "it": "Completato", "zh": "完成", "ja": "完了", "pt": "Concluído", "ar": "تم"},
    "dlg_clean_done": {"ru": "Было {old} → Стало {new} МБ\n{f}", "en": "Was {old} → Now {new} MB\n{f}", "fr": "Avant {old} → Maintenant {new} Mo\n{f}", "de": "Vorher {old} → Jetzt {new} MB\n{f}", "es": "Antes {old} → Ahora {new} MB\n{f}", "it": "Prima {old} → Ora {new} MB\n{f}", "zh": "原大小 {old} → 现大小 {new} MB\n{f}", "ja": "変更前 {old} → 変更後 {new} MB\n{f}", "pt": "Antes {old} → Agora {new} MB\n{f}", "ar": "كان {old} ← أصبح {new} MB\n{f}"},
    "dlg_err_title": {"ru": "Ошибка", "en": "Error", "fr": "Erreur", "de": "Fehler", "es": "Error", "it": "Errore", "zh": "错误", "ja": "エラー", "pt": "Erro", "ar": "خطأ"},
    "dlg_err_code": {"ru": "Код {c}", "en": "Exit code {c}", "fr": "Code {c}", "de": "Fehlercode {c}", "es": "Código {c}", "it": "Codice {c}", "zh": "退出代码 {c}", "ja": "終了コード {c}", "pt": "Código {c}", "ar": "رمز الخطأ {c}"},
    "dlg_empty_q_title": {"ru": "Очередь пуста", "en": "Queue is Empty", "fr": "File vide", "de": "Warteschlange leer", "es": "Cola vacía", "it": "Coda vuota", "zh": "队列为空", "ja": "キューが空です", "pt": "Fila vazia", "ar": "القائمة فارغة"},
    "dlg_empty_q_msg": {
        "ru": "Выберите файл, битрейт и нажмите «Применить».",
        "en": "Select a file, bitrate and click «Apply».",
        "fr": "Sélectionnez un fichier, un débit et cliquez sur «Appliquer».",
        "de": "Datei und Bitrate wählen und «Anwenden» klicken.",
        "es": "Seleccione un archivo, bitrate y pulse «Aplicar».",
        "it": "Seleziona un file, bitrate e clicca «Applica».",
        "zh": "请选择文件、设置码率并点击“应用”。",
        "ja": "ファイルとビットレートを選択し、「適用」をクリックしてください。",
        "pt": "Selecione um arquivo, bitrate e clique em «Aplicar».",
        "ar": "اختر ملفاً ومعدل بت واضغط «تطبيق»."
    },
    "ai_prompt": {
        "ru": "Подбери параметры FFmpeg для HEVC:\n\n",
        "en": "Suggest optimal FFmpeg parameters for HEVC:\n\n",
        "fr": "Suggère des paramètres FFmpeg optimaux pour HEVC :\n\n",
        "de": "Empfiehl optimale FFmpeg-Parameter für HEVC:\n\n",
        "es": "Sugiere parámetros FFmpeg óptimos para HEVC:\n\n",
        "it": "Suggerisci parametri FFmpeg ottimali per HEVC:\n\n",
        "zh": "请为 HEVC 编码推荐最佳 FFmpeg 参数：\n\n",
        "ja": "HEVCエンコードに最適なFFmpegパラメータを提案してください：\n\n",
        "pt": "Sugira parâmetros FFmpeg ideais para HEVC:\n\n",
        "ar": "اقترح أفضل إعدادات FFmpeg لترميز HEVC:\n\n"
    },

    # База фильтров
    "fdb_title": {"ru": "📚 База фильтров FFmpeg", "en": "📚 FFmpeg Filter Database", "fr": "📚 Base de filtres FFmpeg", "de": "📚 FFmpeg-Filterdatenbank", "es": "📚 Base de filtros FFmpeg", "it": "📚 Database filtri FFmpeg", "zh": "📚 FFmpeg 滤镜库", "ja": "📚 FFmpeg フィルターDB", "pt": "📚 Banco de Filtros FFmpeg", "ar": "📚 قاعدة فلاتر FFmpeg"},
    "fdb_list": {"ru": "Список фильтров", "en": "Filter List", "fr": "Liste des filtres", "de": "Filterliste", "es": "Lista de filtros", "it": "Elenco filtri", "zh": "滤镜列表", "ja": "フィルター一覧", "pt": "Lista de filtros", "ar": "قائمة الفلاتر"},
    "fdb_details": {"ru": "Детали и параметры", "en": "Details & Parameters", "fr": "Détails et paramètres", "de": "Details & Parameter", "es": "Detalles y parámetros", "it": "Dettagli e parametri", "zh": "详情与参数", "ja": "詳細とパラメータ", "pt": "Detalhes e parâmetros", "ar": "التفاصيل والإعدادات"},
    "fdb_name": {"ru": "Название:", "en": "Name:", "fr": "Nom :", "de": "Name:", "es": "Nombre:", "it": "Nome:", "zh": "名称:", "ja": "名前:", "pt": "Nome:", "ar": "الاسم:"},
    "fdb_params": {"ru": "Строка фильтра (-vf):", "en": "Filter String (-vf):", "fr": "Chaîne de filtre (-vf) :", "de": "Filter-String (-vf):", "es": "Cadena de filtro (-vf):", "it": "Stringa filtro (-vf):", "zh": "滤镜参数 (-vf):", "ja": "フィルター文字列 (-vf):", "pt": "String de filtro (-vf):", "ar": "نص الفلتر (-vf):"},
    "fdb_desc": {"ru": "Описание:", "en": "Description:", "fr": "Description :", "de": "Beschreibung:", "es": "Descripción:", "it": "Descrizione:", "zh": "说明:", "ja": "説明:", "pt": "Descrição:", "ar": "الوصف:"},
    "fdb_replace": {"ru": "✅ Заменить (-vf)", "en": "✅ Replace (-vf)", "fr": "✅ Remplacer (-vf)", "de": "✅ Ersetzen (-vf)", "es": "✅ Reemplazar (-vf)", "it": "✅ Sostituisci (-vf)", "zh": "✅ 替换 (-vf)", "ja": "✅ 置換 (-vf)", "pt": "✅ Substituir (-vf)", "ar": "✅ استبدال (-vf)"},
    "fdb_append": {"ru": "➕ Добавить через запятую", "en": "➕ Append (comma)", "fr": "➕ Ajouter (virgule)", "de": "➕ Anhängen (Komma)", "es": "➕ Añadir con coma", "it": "➕ Aggiungi (virgola)", "zh": "➕ 追加 (逗号分隔)", "ja": "➕ カンマ区切りで追加", "pt": "➕ Adicionar (vírgula)", "ar": "➕ إضافة بفاصلة"},
    "fdb_save": {"ru": "💾 Сохранить в базу", "en": "💾 Save to DB", "fr": "💾 Enregistrer", "de": "💾 Speichern", "es": "💾 Guardar en BD", "it": "💾 Salva nel DB", "zh": "💾 保存到库", "ja": "💾 DBに保存", "pt": "💾 Salvar no BD", "ar": "💾 حفظ في القاعدة"},
    "fdb_close": {"ru": "Закрыть", "en": "Close", "fr": "Fermer", "de": "Schließen", "es": "Cerrar", "it": "Chiudi", "zh": "关闭", "ja": "閉じる", "pt": "Fechar", "ar": "إغلاق"},
    "fdb_save_err": {"ru": "Не удалось сохранить базу: {e}", "en": "Failed to save database: {e}", "fr": "Échec de sauvegarde : {e}", "de": "Speichern fehlgeschlagen: {e}", "es": "Error al guardar BD: {e}", "it": "Salvataggio fallito: {e}", "zh": "保存失败: {e}", "ja": "保存に失敗しました: {e}", "pt": "Falha ao salvar BD: {e}", "ar": "فشل الحفظ: {e}"}
}


def t(key: str, lang: str = "ru", **kwargs) -> str:
    item = TRANSLATIONS.get(key)
    if not item:
        return key
    text = item.get(lang, item.get("en", key))
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text


