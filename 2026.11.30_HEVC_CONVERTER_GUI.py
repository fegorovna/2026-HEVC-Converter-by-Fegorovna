import os, sys, json, shutil, subprocess, threading, re
import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from locales import LANGUAGES, LANG_NAMES_TO_CODE, t

SCRIPT_DIR = os.path.dirname(os.path.abspath(sys.argv[0])) if getattr(sys, 'frozen', False) else (
    os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
)
LOG_FILE = os.path.join(SCRIPT_DIR, "converter_log.txt")
SETTINGS_FILE = os.path.join(SCRIPT_DIR, "settings.json")


def load_saved_lang():
    try:
        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                lang = data.get("lang", "en")
                if lang in LANGUAGES:
                    return lang
    except Exception:
        pass
    return "en"


def save_lang(lang):
    try:
        data = {}
        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        data["lang"] = lang
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def write_file_log(msg):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg.strip()}\n")
    except Exception:
        pass


LOSSLESS_AUDIO_CODECS = {"flac", "alac", "truehd", "mlp", "wavpack", "ape", "tta", "tak", "dts_hd"}


def is_lossless_audio(a):
    if not a:
        return False
    c = (a.get("codec_name") or "").lower()
    p = (a.get("profile") or "").lower()
    if c.startswith("pcm_") or c in LOSSLESS_AUDIO_CODECS:
        return True
    if c == "dts" and ("ma" in p or "hd" in p):
        return True
    return False


BITRATE_MBPS = [1, 2, 3, 5, 10, 15, 20, 25, 30, 40, 50]
ENHANCE_FILTERS = [
    "",
    "unsharp=3:3:0.35:3:3:0.0",
    "unsharp=3:3:0.55:3:3:0.0",
    "hqdn3d=1.5:1.5:3:3,unsharp=3:3:0.40:3:3:0.0"
]

BPP_CALM_8BIT = 0.40
BPP_CALM_10BIT = 0.45


def get_bitrate_labels(lang):
    u = t("mbps_unit", lang)
    return [f"{b} {u}" for b in BITRATE_MBPS]


def get_res_options(lang):
    return [t(f"res_{i}", lang) for i in range(9)]


def get_enh_options(lang):
    return [t(f"enh_{i}", lang) for i in range(4)]


def get_bin(name):
    if getattr(sys, 'frozen', False):
        base = getattr(sys, '_MEIPASS', os.path.dirname(sys.executable))
        for sub in ("", "bin"):
            local = os.path.join(base, sub, f"{name}.exe") if sub else os.path.join(base, f"{name}.exe")
            if os.path.exists(local):
                return local
    local = os.path.join(SCRIPT_DIR, f"{name}.exe")
    if os.path.exists(local):
        return local
    local_bin = os.path.join(SCRIPT_DIR, "bin", f"{name}.exe")
    if os.path.exists(local_bin):
        return local_bin
    return shutil.which(name) or name
def probe_file(path):
    cmd = [get_bin("ffprobe"), "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", path]
    si = subprocess.STARTUPINFO() if os.name == "nt" else None
    if si:
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", startupinfo=si)
        return json.loads(res.stdout)
    except Exception as e:
        return {"error": str(e)}


def parse_fps(s):
    if not s or "/" not in s:
        return s or "25"
    try:
        n, d = map(float, s.split("/"))
        val = n / d
        return str(int(round(val))) if abs(val - round(val)) < 0.01 else f"{val:.3f}"
    except Exception:
        return "25"


def fps_to_float(fps_str):
    try:
        clean = str(fps_str).strip().split()[0].strip()
        if "/" in clean:
            n, d = map(float, clean.split("/"))
            return n / d if d > 0 else 25.0
        return float(clean)
    except Exception:
        return 25.0


def parse_target_res(res_idx, ow, oh):
    if res_idx == 0 or res_idx is None:
        return ow, oh
    heights = {1: 2160, 2: 1440, 3: 1080, 4: 720, 5: 480}
    if res_idx in heights:
        th = heights[res_idx]
        tw = int(round((ow * th / float(oh)) / 2.0)) * 2 if oh > 0 else ow
        return tw, th
    boxes = {6: (3840, 2160), 7: (1920, 1080), 8: (1280, 720)}
    if res_idx in boxes and ow > 0 and oh > 0:
        bw, bh = boxes[res_idx]
        sc = min(bw / float(ow), bh / float(oh))
        return int(round((ow * sc) / 2.0)) * 2, int(round((oh * sc) / 2.0)) * 2
    return ow, oh


def parse_bitrate_kbps(txt):
    if not txt:
        return 0
    s = str(txt).strip().lower().replace(",", ".").replace(" ", "")
    m = re.search(r'(\d+(?:\.\d+)?)', s)
    if not m:
        return 0
    try:
        v = float(m.group(1))
        if "kbps" in s or (v >= 500 and ("k" in s or "к" in s)):
            return int(round(v))
        return int(round(v * 1000))
    except Exception:
        return 0


def estimate_padding_mb(data):
    try:
        fmt = data.get("format", {})
        streams = data.get("streams", [])
        file_mb = int(fmt.get("size", 0)) / 1048576.0
        dur = float(fmt.get("duration", 0))
        if file_mb <= 0 or dur <= 0:
            return 0, file_mb, 0
        real_bps = 0
        for s in streams:
            br = s.get("bit_rate")
            if br and br != "N/A":
                try:
                    real_bps += int(br)
                except Exception:
                    pass
        if real_bps <= 0:
            return 0, file_mb, 0
        real_mb = (real_bps * dur) / 8.0 / 1048576.0
        pad_mb = max(0, file_mb - real_mb)
        pct = (pad_mb / file_mb * 100) if file_mb > 0 else 0
        if pct < 15:
            return 0, file_mb, 0
        return round(pad_mb, 1), round(real_mb, 1), round(pct, 1)
    except Exception:
        return 0, 0, 0


def analyzer_ceiling(w, h, fps, bit_depth, res_idx, orig_video_mbps, lang="ru"):
    tw, th = parse_target_res(res_idx, w, h)
    if tw <= 0 or th <= 0 or fps <= 0:
        return 0.0, t("ceil_calc_err", lang), tw, th
    bpp = BPP_CALM_10BIT if bit_depth == "10bit" else BPP_CALM_8BIT
    ceiling = (tw * th * fps * bpp) / 1_000_000.0
    reason = f"{bpp} {t('bpp_unit', lang)} × {tw}×{th} × {fps:.2f} fps"
    if orig_video_mbps and orig_video_mbps > 0:
        cap = orig_video_mbps * 0.95
        if cap < ceiling:
            ceiling = cap
            reason += f"; {t('ceil_src', lang)} {orig_video_mbps:.1f} Mb/s"
    return round(ceiling, 1), reason, tw, th
def estimate_size_mb(w, h, fps_str, dur, br_kbps, preset, audio_mode, lossless_a, orig_mb,
                     res_idx=0, bit_depth="8bit", vf_str="", x265_str="", cal_mbps=None):
    if dur <= 0 or w <= 0 or h <= 0:
        return 0, 0
    fps = fps_to_float(fps_str)
    if "bwdif=mode=1" in str(vf_str) and fps <= 30.5:
        fps *= 2.0
    am = ("both" if lossless_a else "aac") if audio_mode == "auto" else audio_mode
    a_mbps = 0.540 if am == "both" else (0.305 if am == "aac" else (0.235 if am == "opus" else 0.0))
    if cal_mbps and cal_mbps > 0:
        v_mbps = float(cal_mbps)
    else:
        v_mbps = (br_kbps * 0.94) / 1000.0
    est_mb = (((v_mbps + a_mbps) * dur) / 8.0) * 1.015
    ratio = (orig_mb / est_mb) if (orig_mb > 0 and est_mb > 0) else 0
    return round(est_mb, 1), round(ratio, 1)


def analyze_probe(data, lang="ru"):
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v:
        return "unknown", {}, "No video stream found!", False
    codec = v.get("codec_name", "unknown")
    w, h = v.get("width", 0), v.get("height", 0)
    sar = v.get("sample_aspect_ratio", "1:1")
    if sar in ("0:1", "N/A", ""):
        sar = "1:1"
    raw_fps = v.get("r_frame_rate", "25/1")
    fps = parse_fps(raw_fps)
    scan = v.get("field_order", "progressive")
    if not scan or scan == "unknown":
        scan = "progressive"
    color = v.get("color_primaries") or v.get("color_space") or ("bt709" if h >= 720 else "bt470bg")
    sig = f"{codec}|{w}x{h}|{sar}|{fps}|{scan}|{color}"
    vf = []
    tfps = raw_fps if "/" in raw_fps and fps == "59.940" else fps
    if scan in ("bb", "bt", "tt", "tb"):
        parity = "bff" if scan in ("bb", "bt") else "tff"
        vf.append(f"bwdif=mode=1:parity={parity}:deint=0")
        tfps = str(int(round(float(fps) * 2))) if fps.replace(".", "").isdigit() else "50"
    if sar != "1:1" and w > 0 and h > 0:
        try:
            sn, sd = map(int, sar.split(":"))
            nw = int(round((w * sn / sd) / 2.0)) * 2
            vf.append(f"scale={nw}:{h}:flags=spline,setsar=1:1")
        except Exception:
            pass
    ctags = "colorprim=bt709:transfer=bt709:colormatrix=bt709" if "709" in color else (
            "colorprim=smpte170m:transfer=smpte170m:colormatrix=smpte170m" if "170m" in color or "601" in color else
            "colorprim=bt470bg:transfer=bt470bg:colormatrix=bt470bg")
    lossless_a = is_lossless_audio(a)
    draft = {
        "name": f"{w}x{h} ({fps}p)", "vf": ",".join(vf), "fps": tfps,
        "br_mbps": 20, "preset": "medium", "bit_depth": "8bit",
        "audio_mode": ("auto" if a else "none"),
        "x265_params": f"no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70:{ctags}",
        "res_idx": 0, "enh_idx": 0,
    }
    fmt = data.get("format", {})
    dur = float(fmt.get("duration", 0))
    pad_mb, real_mb, pad_pct = estimate_padding_mb(data)
    mb_u = t("mb_unit", lang)
    sec_u = t("sec_unit", lang)
    pad_line = (f"\n\n⚠️ CONTAINER JUNK: {pad_mb} {mb_u} ({pad_pct}%) — real streams ~{real_mb} {mb_u}\n"
                f"   → {t('btn_clean_cont', lang)}" if pad_mb > 0 else "")
    draft["_pad_mb"] = pad_mb
    draft["_pad_pct"] = pad_pct
    aud_lbl = "LOSSLESS -> 2 tracks (AAC 320k + Opus 256k)" if lossless_a else "Lossy -> 1 track (AAC 320k Max)"
    rep = (
        f"=== STREAM PASSPORT ===\n"
        f"File: {os.path.basename(fmt.get('filename', ''))}\n"
        f"Format: {fmt.get('format_name', '').upper()} | {int(fmt.get('size', 0))//1048576} {mb_u} | {int(dur//60)}{t('min_short', lang)} {int(dur%60)}{t('sec_short', lang)}\n"
        f"Start PTS: {fmt.get('start_time', '0')} {sec_u}\n\n"
        f"=== FINGERPRINT ===\n{sig}\n\n"
        f"=== VIDEO ===\nCodec: {codec} ({v.get('profile', '')}) | Frame: {w}x{h} (SAR {sar})\n"
        f"FPS: {fps} ({raw_fps}) | Scan: {scan}\n"
        f"Color: {v.get('color_primaries','N/A')} / {v.get('color_transfer','N/A')} / {v.get('color_space','N/A')}\n\n"
        f"=== AUDIO ===\n"
        + (f"{a.get('codec_name')} ({a.get('profile', 'std')}) | {a.get('sample_rate')} Hz | {a.get('channels')} ch\nAuto audio: {aud_lbl}" if a else "None")
        + pad_line
    )
    return sig, draft, rep, lossless_a


class HevcArchiveApp:
    def __init__(self, root):
        self.root = root
        self.lang = load_saved_lang()
        self.root.title(t("app_title", self.lang))
        try:
            ico_p = os.path.join(getattr(sys, '_MEIPASS', SCRIPT_DIR), "app.ico")
            if os.path.exists(ico_p): self.root.iconbitmap(ico_p)
        except Exception: pass
        self.root.geometry("1480x860")
        try: self.root.state("zoomed")
        except Exception: pass
        self.root.minsize(1180, 700)
        self.files = {}
        self.cur_file = None
        self.is_running = False
        self.stop_flag = False
        self.proc = None
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("TButton", padding=5, font=("Segoe UI", 9))
        style.configure("Accent.TButton", padding=6, font=("Segoe UI", 9, "bold"))
        style.configure("Treeview", rowheight=26, font=("Segoe UI", 9))
        style.configure("Green.Horizontal.TProgressbar", thickness=18, troughcolor="#E2E8F0", background="#16A34A")
        self.build_ui()
    def build_ui(self):
        L = self.lang
        top = ttk.Frame(self.root, padding=8)
        top.pack(fill=tk.X)
        try:
            lg_p = os.path.join(getattr(sys, '_MEIPASS', SCRIPT_DIR), "logo_gui.png")
            if os.path.exists(lg_p):
                self._logo_img = tk.PhotoImage(file=lg_p)
                lbl_logo = tk.Label(top, image=self._logo_img, cursor="hand2")
                lbl_logo.pack(side=tk.LEFT, padx=(0, 8))
                lbl_logo.bind("<Button-1>", lambda _: messagebox.showinfo("Fegorovna", "2026 HEVC Converter by Fegorovna aka Ilan Mask\nAudio Tools MusicBrainz & Discogs Data\n\nFFmpeg / libx265 Archive Suite"))
        except Exception:
            pass

        self.btn_add_files = ttk.Button(top, text=t("btn_add_files", L), command=self.add_files)
        self.btn_add_files.pack(side=tk.LEFT, padx=3)
        self.btn_add_folder = ttk.Button(top, text=t("btn_add_folder", L), command=self.add_folder)
        self.btn_add_folder.pack(side=tk.LEFT, padx=3)
        self.btn_del = ttk.Button(top, text=t("btn_del", L), command=self.del_file)
        self.btn_del.pack(side=tk.LEFT, padx=3)
        self.btn_clear = ttk.Button(top, text=t("btn_clear", L), command=self.clear_all)
        self.btn_clear.pack(side=tk.LEFT, padx=3)

        ttk.Separator(top, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)
        self.btn_approve_all = ttk.Button(top, text=t("btn_approve_all", L), command=self.approve_all)
        self.btn_approve_all.pack(side=tk.LEFT, padx=3)

        self.btn_start = ttk.Button(top, text=t("btn_start", L), style="Accent.TButton", command=self.start_queue)
        self.btn_start.pack(side=tk.RIGHT, padx=3)
        self.btn_stop = ttk.Button(top, text=t("btn_stop", L), state=tk.DISABLED, command=self.stop_queue)
        self.btn_stop.pack(side=tk.RIGHT, padx=3)

        # Переключатель языков (10 языков)
        ttk.Separator(top, orient=tk.VERTICAL).pack(side=tk.RIGHT, fill=tk.Y, padx=8)
        self.v_lang = tk.StringVar(value=LANGUAGES.get(L, LANGUAGES["en"]))
        self.cb_lang = ttk.Combobox(top, textvariable=self.v_lang, values=list(LANGUAGES.values()),
                                    state="readonly", width=16)
        self.cb_lang.pack(side=tk.RIGHT, padx=3)
        self.cb_lang.bind("<<ComboboxSelected>>", self.on_lang_change)
        self.lbl_lang = ttk.Label(top, text=t("lbl_lang", L), font=("Segoe UI", 9, "bold"))
        self.lbl_lang.pack(side=tk.RIGHT, padx=(3, 0))

        status_bar = tk.Frame(self.root, bg="#E2E8F0", padx=8, pady=5, bd=1, relief=tk.SOLID)
        status_bar.pack(side=tk.TOP, fill=tk.X, padx=8, pady=(0, 4))
        self.prog = tk.DoubleVar(value=0)
        ttk.Progressbar(status_bar, variable=self.prog, maximum=100, style="Green.Horizontal.TProgressbar").pack(fill=tk.X, pady=(0, 4))
        self.lbl_st = tk.Label(status_bar, text=t("st_ready_init", L),
                               anchor=tk.W, bg="#0F172A", fg="#38BDF8", font=("Consolas", 10, "bold"), padx=8, pady=4)
        self.lbl_st.pack(fill=tk.X)

        cols = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        cols.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)

        self.c1 = ttk.LabelFrame(cols, text=t("frame_queue", L), padding=6)
        cols.add(self.c1, weight=1)
        self.tree = ttk.Treeview(self.c1, columns=("q", "f", "t", "est", "s"), show="headings", selectmode="browse")
        for col, key, w in [("q", "col_q", 34), ("f", "col_f", 155), ("t", "col_t", 82), ("est", "col_est", 78), ("s", "col_s", 82)]:
            self.tree.heading(col, text=t(key, L))
            self.tree.column(col, width=w, anchor=tk.W if col == "f" else tk.CENTER, stretch=(col != "q"))
        sb = ttk.Scrollbar(self.c1, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.tree.bind("<Double-1>", self.on_dbl_click)

        self.c2 = ttk.LabelFrame(cols, text=t("frame_passport", L), padding=6)
        cols.add(self.c2, weight=1)
        self.btn_copy_ai = ttk.Button(self.c2, text=t("btn_copy_ai", L), command=self.copy_ai)
        self.btn_copy_ai.pack(fill=tk.X, pady=(0, 6))
        self.txt_rep = scrolledtext.ScrolledText(self.c2, font=("Consolas", 9), bg="#F8F9FA", state=tk.DISABLED)
        self.txt_rep.pack(fill=tk.BOTH, expand=True)

        self.c3 = ttk.LabelFrame(cols, text=t("frame_settings", L), padding=6)
        cols.add(self.c3, weight=2)

        odf = ttk.Frame(self.c3)
        odf.pack(fill=tk.X, pady=(0, 4))
        odf.columnconfigure(1, weight=1)
        self.lbl_outdir = ttk.Label(odf, text=t("lbl_outdir", L), font=("Segoe UI", 9, "bold"))
        self.lbl_outdir.grid(row=0, column=0, sticky=tk.W, padx=(0, 4))
        self.v_outdir = tk.StringVar(value="")
        ttk.Entry(odf, textvariable=self.v_outdir).grid(row=0, column=1, sticky="ew", padx=(0, 4))
        self.btn_browse = ttk.Button(odf, text=t("btn_browse", L), width=10, command=self.pick_outdir)
        self.btn_browse.grid(row=0, column=2)

        self.lbl_analyzer = tk.Label(self.c3, text=t("analyzer_empty", L),
                                     wraplength=420, justify=tk.LEFT, bg="#FFF7E6", fg="#7A4A00",
                                     font=("Consolas", 8, "bold"), padx=6, pady=4, relief=tk.GROOVE)
        self.lbl_analyzer.pack(fill=tk.X, pady=(0, 4))

        top_grid = ttk.Frame(self.c3)
        top_grid.pack(fill=tk.X, pady=(0, 4))
        top_grid.columnconfigure(0, weight=1, uniform="c3g")
        top_grid.columnconfigure(1, weight=1, uniform="c3g")

        self.lbl_bitrate = ttk.Label(top_grid, text=t("lbl_bitrate", L), font=("Segoe UI", 9, "bold"), foreground="#B91C1C")
        self.lbl_bitrate.grid(row=0, column=0, sticky=tk.W, padx=(0, 4))
        self.v_br = tk.StringVar(value=f"20 {t('mbps_unit', L)}")
        self.cb_br = ttk.Combobox(top_grid, textvariable=self.v_br, values=get_bitrate_labels(L), state="normal",
                                  font=("Segoe UI", 10, "bold"), foreground="#000000")
        self.cb_br.grid(row=1, column=0, sticky="nsew", padx=(0, 4), pady=(0, 4))
        self.cb_br.bind("<<ComboboxSelected>>", lambda _: self.update_est_label())
        self.cb_br.bind("<KeyRelease>", lambda _: self.update_est_label())
        self.cb_br.bind("<FocusOut>", lambda _: self.update_est_label())

        self.lbl_forecast = ttk.Label(top_grid, text=t("lbl_forecast", L), font=("Segoe UI", 9, "bold"))
        self.lbl_forecast.grid(row=0, column=1, sticky=tk.W, padx=(4, 0))
        self.lbl_prof_desc = tk.Label(top_grid, text=t("prof_desc_empty", L),
                                      wraplength=210, justify=tk.LEFT, bg="#EEF5FF", fg="#1B3A57",
                                      font=("Segoe UI", 8), padx=6, pady=3, relief=tk.GROOVE)
        self.lbl_prof_desc.grid(row=1, column=1, sticky="nsew", padx=(4, 0), pady=(0, 4))

        self.lbl_tpl_name = ttk.Label(top_grid, text=t("lbl_tpl_name", L))
        self.lbl_tpl_name.grid(row=2, column=0, sticky=tk.W, padx=(0, 4))
        self.v_name = tk.StringVar()
        ttk.Entry(top_grid, textvariable=self.v_name).grid(row=3, column=0, sticky="ew", padx=(0, 4))

        self.lbl_filters = ttk.Label(top_grid, text=t("lbl_filters", L))
        self.lbl_filters.grid(row=2, column=1, sticky=tk.W, padx=(4, 0))
        vff = ttk.Frame(top_grid)
        vff.grid(row=3, column=1, sticky="ew", padx=(4, 0))
        vff.columnconfigure(0, weight=1)
        self.v_vf = tk.StringVar()
        ttk.Entry(vff, textvariable=self.v_vf).grid(row=0, column=0, sticky="ew", padx=(0, 3))
        ttk.Button(vff, text="📚", width=3, command=self.open_filters_db).grid(row=0, column=1)
        self.c3.bind("<Configure>", lambda e: (self.lbl_analyzer.config(wraplength=max(220, e.width - 24)),
                                               self.lbl_prof_desc.config(wraplength=max(140, (e.width // 2) - 24))))

        gp = ttk.Frame(self.c3)
        gp.pack(fill=tk.X, pady=2)
        gp.columnconfigure(0, weight=1)
        gp.columnconfigure(1, weight=1)

        ttk.Label(gp, text="FPS (CFR):").grid(row=0, column=0, sticky=tk.W)
        self.v_fps = tk.StringVar(value="30000/1001 (29.97 NTSC)")
        cb_fps = ttk.Combobox(gp, textvariable=self.v_fps, values=[
            "24000/1001 (23.976 Film NTSC)", "24 (Cinema / Blu-ray)", "25 (PAL / DVD)",
            "30000/1001 (29.97 NTSC)", "30 (Web / Cameras)", "48 (24p x2)",
            "50 (25p x2 / PAL 50i->50p)", "60000/1001 (59.94 NTSC x2)", "60 (30p x2)"])
        cb_fps.grid(row=1, column=0, sticky="ew", padx=(0, 4), pady=(0, 4))
        cb_fps.bind("<<ComboboxSelected>>", lambda _: self.update_est_label())

        ttk.Label(gp, text="Preset:").grid(row=0, column=1, sticky=tk.W, padx=(4, 0))
        self.v_pre = tk.StringVar(value="medium")
        cb_pre = ttk.Combobox(gp, textvariable=self.v_pre, values=["slower", "slow", "medium", "fast"])
        cb_pre.grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=(0, 4))

        self.lbl_bit_depth = ttk.Label(gp, text=t("lbl_bit_depth", L))
        self.lbl_bit_depth.grid(row=2, column=0, sticky=tk.W)
        self.v_bit = tk.StringVar(value="8bit")
        cb_bit = ttk.Combobox(gp, textvariable=self.v_bit, values=["8bit", "10bit"], state="readonly")
        cb_bit.grid(row=3, column=0, sticky="ew", padx=(0, 4), pady=(0, 4))
        cb_bit.bind("<<ComboboxSelected>>", lambda _: self.update_est_label())

        self.lbl_audio = ttk.Label(gp, text=t("lbl_audio", L))
        self.lbl_audio.grid(row=2, column=1, sticky=tk.W, padx=(4, 0))
        self.v_aud = tk.StringVar(value="auto")
        cb_aud = ttk.Combobox(gp, textvariable=self.v_aud, values=["auto", "both", "aac", "opus", "none"], state="readonly")
        cb_aud.grid(row=3, column=1, sticky="ew", padx=(4, 0), pady=(0, 4))
        cb_aud.bind("<<ComboboxSelected>>", lambda _: self.update_est_label())

        self.lbl_resolution = ttk.Label(gp, text=t("lbl_resolution", L))
        self.lbl_resolution.grid(row=4, column=0, columnspan=2, sticky=tk.W)
        res_vals = get_res_options(L)
        self.v_res = tk.StringVar(value=res_vals[0])
        self.cb_res = ttk.Combobox(gp, textvariable=self.v_res, values=res_vals, state="readonly")
        self.cb_res.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(0, 4))
        self.cb_res.bind("<<ComboboxSelected>>", lambda _: self.update_est_label())

        self.lbl_enhance = ttk.Label(gp, text=t("lbl_enhance", L))
        self.lbl_enhance.grid(row=6, column=0, columnspan=2, sticky=tk.W)
        enh_vals = get_enh_options(L)
        self.v_enh = tk.StringVar(value=enh_vals[0])
        self.cb_enh = ttk.Combobox(gp, textvariable=self.v_enh, values=enh_vals, state="readonly")
        self.cb_enh.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(0, 4))

        ttk.Label(self.c3, text="x265-params:").pack(anchor=tk.W)
        self.v_x265 = tk.StringVar(value="no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70")
        ttk.Entry(self.c3, textvariable=self.v_x265).pack(fill=tk.X, pady=(0, 4))

        bf = ttk.Frame(self.c3)
        bf.pack(fill=tk.X, pady=2)
        bf.columnconfigure(0, weight=1)
        bf.columnconfigure(1, weight=1)
        self.btn_apply_cur = ttk.Button(bf, text=t("btn_apply_cur", L), style="Accent.TButton", command=self.apply_cur)
        self.btn_apply_cur.grid(row=0, column=0, sticky="ew", padx=(0, 2))
        self.btn_apply_all = ttk.Button(bf, text=t("btn_apply_all", L), command=self.apply_all)
        self.btn_apply_all.grid(row=0, column=1, sticky="ew", padx=(2, 0))

        self.btn_test_10s = ttk.Button(self.c3, text=t("btn_test_10s", L), style="Accent.TButton", command=self.run_test)
        self.btn_test_10s.pack(fill=tk.X, pady=(4, 3))
        self.btn_clean_cont = ttk.Button(self.c3, text=t("btn_clean_cont", L), command=self.clean_selected)
        self.btn_clean_cont.pack(fill=tk.X, pady=(0, 5))

        self.lbl_ffmpeg_log = ttk.Label(self.c3, text=t("lbl_ffmpeg_log", L))
        self.lbl_ffmpeg_log.pack(anchor=tk.W)
        self.txt_log = scrolledtext.ScrolledText(self.c3, height=6, font=("Consolas", 8), bg="#1E1E1E", fg="#D4D4D4")
        self.txt_log.pack(fill=tk.BOTH, expand=True)

    def on_lang_change(self, _=None):
        chosen = self.v_lang.get()
        new_lang = LANG_NAMES_TO_CODE.get(chosen, "ru")
        if new_lang == self.lang:
            return
        res_idx = max(0, self.cb_res.current())
        enh_idx = max(0, self.cb_enh.current())
        cur_kbps = parse_bitrate_kbps(self.v_br.get())

        self.lang = new_lang
        save_lang(new_lang)
        L = self.lang

        self.root.title(t("app_title", L))
        self.btn_add_files.config(text=t("btn_add_files", L))
        self.btn_add_folder.config(text=t("btn_add_folder", L))
        self.btn_del.config(text=t("btn_del", L))
        self.btn_clear.config(text=t("btn_clear", L))
        self.btn_approve_all.config(text=t("btn_approve_all", L))
        self.btn_start.config(text=t("btn_start", L))
        self.btn_stop.config(text=t("btn_stop", L))
        self.lbl_lang.config(text=t("lbl_lang", L))
        self.lbl_st.config(text=t("st_ready_init", L))

        self.c1.config(text=t("frame_queue", L))
        for col, key in [("q", "col_q"), ("f", "col_f"), ("t", "col_t"), ("est", "col_est"), ("s", "col_s")]:
            self.tree.heading(col, text=t(key, L))

        self.c2.config(text=t("frame_passport", L))
        self.btn_copy_ai.config(text=t("btn_copy_ai", L))
        self.c3.config(text=t("frame_settings", L))
        self.lbl_outdir.config(text=t("lbl_outdir", L))
        self.btn_browse.config(text=t("btn_browse", L))
        self.lbl_bitrate.config(text=t("lbl_bitrate", L))
        self.lbl_forecast.config(text=t("lbl_forecast", L))
        self.lbl_tpl_name.config(text=t("lbl_tpl_name", L))
        self.lbl_filters.config(text=t("lbl_filters", L))
        self.lbl_bit_depth.config(text=t("lbl_bit_depth", L))
        self.lbl_audio.config(text=t("lbl_audio", L))
        self.lbl_resolution.config(text=t("lbl_resolution", L))
        self.lbl_enhance.config(text=t("lbl_enhance", L))
        self.btn_apply_cur.config(text=t("btn_apply_cur", L))
        self.btn_apply_all.config(text=t("btn_apply_all", L))
        self.btn_test_10s.config(text=t("btn_test_10s", L))
        self.btn_clean_cont.config(text=t("btn_clean_cont", L))
        self.lbl_ffmpeg_log.config(text=t("lbl_ffmpeg_log", L))

        self.cb_br.config(values=get_bitrate_labels(L))
        if cur_kbps > 0:
            mbps_val = int(cur_kbps // 1000) if cur_kbps % 1000 == 0 else round(cur_kbps / 1000.0, 1)
            self.v_br.set(f"{mbps_val} {t('mbps_unit', L)}")

        res_vals = get_res_options(L)
        self.cb_res.config(values=res_vals)
        self.v_res.set(res_vals[min(res_idx, len(res_vals) - 1)])

        enh_vals = get_enh_options(L)
        self.cb_enh.config(values=enh_vals)
        self.v_enh.set(enh_vals[min(enh_idx, len(enh_vals) - 1)])

        for fp in self.files:
            self.refresh_row(fp)
        self.update_est_label()
    def pick_outdir(self):
        fld = filedialog.askdirectory(title=t("dlg_outdir", self.lang))
        if fld:
            self.v_outdir.set(os.path.normpath(fld))

    def open_filters_db(self):
        L = self.lang
        db_path = os.path.join(SCRIPT_DIR, "filters_db.json")
        default_filters = [
            {"name": "unsharp (sharpen)", "params": "unsharp=3:3:0.35:3:3:0.0", "desc": "Soft sharpening without halos."},
            {"name": "hqdn3d (denoise)", "params": "hqdn3d=1.5:1.5:6:6", "desc": "Light spatial-temporal denoiser."},
            {"name": "bwdif (deinterlace)", "params": "bwdif=mode=send_field:parity=auto:deint=all", "desc": "High quality deinterlacing (50i -> 50p)."},
            {"name": "eq (contrast/color)", "params": "eq=contrast=1.04:brightness=0.01:saturation=1.08", "desc": "Subtle contrast and saturation boost."},
            {"name": "gradfun (deband)", "params": "gradfun=strength=1.2:radius=16", "desc": "Smooths color banding on gradients."},
            {"name": "deblock (anti-block)", "params": "deblock=filter=weak:block=4", "desc": "Reduces block artifacts on old video."},
            {"name": "crop (trim edges)", "params": "crop=in_w-16:in_h-16:8:8", "desc": "Crops 8px black borders from all sides."},
            {"name": "scale (lanczos)", "params": "scale=1920:1080:flags=lanczos", "desc": "High-quality Lanczos scaling."},
            {"name": "noise (film grain)", "params": "noise=alls=4:allf=t+u", "desc": "Subtle film grain to hide over-smoothing."},
            {"name": "fade (fade-in)", "params": "fade=t=in:st=0:d=1", "desc": "1-second smooth fade-in from black."}
        ]

        if os.path.exists(db_path):
            try:
                with open(db_path, "r", encoding="utf-8") as f:
                    filters_list = json.load(f)
            except Exception:
                filters_list = default_filters
        else:
            filters_list = default_filters

        def save_db():
            try:
                with open(db_path, "w", encoding="utf-8") as f:
                    json.dump(filters_list, f, ensure_ascii=False, indent=2)
            except Exception as e:
                messagebox.showerror(t("dlg_err_title", L), t("fdb_save_err", L, e=e), parent=win)

        win = tk.Toplevel(self.root)
        win.title(t("fdb_title", L))
        win.geometry("700x480")
        win.transient(self.root)
        win.grab_set()

        main_f = ttk.Frame(win, padding=10)
        main_f.pack(fill=tk.BOTH, expand=True)
        main_f.columnconfigure(0, weight=1)
        main_f.columnconfigure(1, weight=2)
        main_f.rowconfigure(0, weight=1)

        lf = ttk.LabelFrame(main_f, text=t("fdb_list", L), padding=6)
        lf.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        lb = tk.Listbox(lf, font=("Segoe UI", 9), exportselection=False)
        sb = ttk.Scrollbar(lf, orient=tk.VERTICAL, command=lb.yview)
        lb.configure(yscrollcommand=sb.set)
        lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)

        rf = ttk.LabelFrame(main_f, text=t("fdb_details", L), padding=8)
        rf.grid(row=0, column=1, sticky="nsew")
        rf.columnconfigure(0, weight=1)

        ttk.Label(rf, text=t("fdb_name", L)).grid(row=0, column=0, sticky=tk.W)
        v_fn = tk.StringVar()
        ttk.Entry(rf, textvariable=v_fn).grid(row=1, column=0, sticky="ew", pady=(0, 6))

        ttk.Label(rf, text=t("fdb_params", L)).grid(row=2, column=0, sticky=tk.W)
        v_fp = tk.StringVar()
        ttk.Entry(rf, textvariable=v_fp, font=("Consolas", 9)).grid(row=3, column=0, sticky="ew", pady=(0, 6))

        ttk.Label(rf, text=t("fdb_desc", L)).grid(row=4, column=0, sticky=tk.W)
        txt_fd = tk.Text(rf, height=5, font=("Segoe UI", 9), wrap=tk.WORD)
        txt_fd.grid(row=5, column=0, sticky="nsew", pady=(0, 8))
        rf.rowconfigure(5, weight=1)

        def refresh_list(select_idx=0):
            lb.delete(0, tk.END)
            for item in filters_list:
                lb.insert(tk.END, f"🎯 {item['name']}")
            if filters_list:
                idx = max(0, min(select_idx, len(filters_list) - 1))
                lb.selection_set(idx)
                on_pick(None)

        def on_pick(_):
            sel = lb.curselection()
            if not sel:
                return
            item = filters_list[sel[0]]
            v_fn.set(item["name"])
            v_fp.set(item["params"])
            txt_fd.delete("1.0", tk.END)
            txt_fd.insert("1.0", item.get("desc", ""))

        def apply_filter(append=False):
            p = v_fp.get().strip()
            if not p:
                return
            cur = self.v_vf.get().strip()
            if append and cur:
                self.v_vf.set(f"{cur},{p}")
            else:
                self.v_vf.set(p)
            win.destroy()

        def add_or_update():
            name = v_fn.get().strip()
            params = v_fp.get().strip()
            desc = txt_fd.get("1.0", tk.END).strip()
            if not name or not params:
                return
            for i, it in enumerate(filters_list):
                if it["name"] == name:
                    filters_list[i] = {"name": name, "params": params, "desc": desc}
                    save_db()
                    refresh_list(i)
                    return
            filters_list.append({"name": name, "params": params, "desc": desc})
            save_db()
            refresh_list(len(filters_list) - 1)

        def del_filter():
            sel = lb.curselection()
            if not sel:
                return
            idx = sel[0]
            filters_list.pop(idx)
            save_db()
            refresh_list(idx)

        lb.bind("<<ListboxSelect>>", on_pick)
        lb.bind("<Double-1>", lambda _: apply_filter(False))

        bf1 = ttk.Frame(rf)
        bf1.grid(row=6, column=0, sticky="ew", pady=(0, 4))
        bf1.columnconfigure(0, weight=1)
        bf1.columnconfigure(1, weight=1)
        ttk.Button(bf1, text=t("fdb_replace", L), style="Accent.TButton", command=lambda: apply_filter(False)).grid(row=0, column=0, sticky="ew", padx=(0, 2))
        ttk.Button(bf1, text=t("fdb_append", L), command=lambda: apply_filter(True)).grid(row=0, column=1, sticky="ew", padx=(2, 0))

        bf2 = ttk.Frame(rf)
        bf2.grid(row=7, column=0, sticky="ew")
        bf2.columnconfigure(0, weight=1)
        bf2.columnconfigure(1, weight=1)
        ttk.Button(bf2, text=t("fdb_save", L), command=add_or_update).grid(row=0, column=0, sticky="ew", padx=(0, 2))
        ttk.Button(bf2, text=t("btn_del", L), command=del_filter).grid(row=0, column=1, sticky="ew", padx=(2, 0))

        ttk.Button(win, text=t("fdb_close", L), command=win.destroy).pack(pady=(0, 8))
        refresh_list(0)
    def out_name(self, fp, rec):
        out_dir = self.v_outdir.get().strip() if hasattr(self, 'v_outdir') else ""
        if out_dir and os.path.isdir(out_dir):
            base = os.path.join(out_dir, os.path.basename(os.path.splitext(fp)[0]))
        else:
            base = os.path.splitext(fp)[0]
        res_idx = rec.get("res_idx", 0)
        res_tags = {
            0: "orig", 1: "2160p", 2: "1440p", 3: "1080p", 4: "720p", 5: "480p",
            6: "3840x2160", 7: "1920x1080", 8: "1280x720"
        }
        res_tag = res_tags.get(res_idx, "orig")
        br_kbps = rec.get("br_kbps", 25000)
        br_tag = f"{br_kbps // 1000}M" if br_kbps > 0 else "auto"
        try:
            fps_val = fps_to_float(rec.get("fps", "25"))
            fps_tag = str(int(round(fps_val))) if abs(fps_val - round(fps_val)) < 0.01 else f"{fps_val:.2f}".rstrip("0").rstrip(".")
        except Exception:
            fps_tag = "25"
        return f"{base}_{res_tag}_{br_tag}_{fps_tag}fps_HEVC.mp4"

    def update_analyzer(self):
        L = self.lang
        if not self.cur_file or self.cur_file not in self.files:
            self.lbl_analyzer.config(text=t("analyzer_empty", L), bg="#FFF7E6", fg="#7A4A00")
            return
        d = self.files[self.cur_file]
        fps = fps_to_float(self.v_fps.get())
        bit_depth = self.v_bit.get()
        res_idx = max(0, self.cb_res.current())
        orig_video_mbps = 0.0
        if d.get("dur", 0) > 0 and d.get("orig_mb", 0) > 0:
            orig_total_mbps = (d["orig_mb"] * 8.0) / d["dur"]
            am = ("both" if d.get("lossless_a") else "aac") if self.v_aud.get() == "auto" else self.v_aud.get()
            a_mbps = 0.540 if am == "both" else (0.305 if am == "aac" else (0.235 if am == "opus" else 0.0))
            orig_video_mbps = max(0.1, orig_total_mbps - a_mbps)
        ceiling, reason, tw, th = analyzer_ceiling(d.get("w", 1920), d.get("h", 1080), fps, bit_depth, res_idx, orig_video_mbps, L)
        cur_kbps = parse_bitrate_kbps(self.v_br.get())
        cur_mbps = cur_kbps / 1000.0
        u = t("mbps_unit", L)
        if ceiling <= 0:
            line, bg, fg = f"⚪ {t('ceil_calc_err', L)}", "#FFF7E6", "#7A4A00"
        elif cur_mbps <= 0:
            line, bg, fg = t("ceil_no_br", L), "#FFF7E6", "#7A4A00"
        elif cur_mbps <= ceiling * 0.9:
            line, bg, fg = t("ceil_below", L), "#E7F6EC", "#065F46"
        elif cur_mbps <= ceiling * 1.1:
            line, bg, fg = t("ceil_opt", L), "#FFF7D6", "#7A4A00"
        else:
            over = int(round((cur_mbps / ceiling - 1) * 100))
            line, bg, fg = t("ceil_over", L, over=over), "#FEE2E2", "#991B1B"
        lines = [
            t("ceil_line1", L, w=tw, h=th, fps=f"{fps:.2f}", bit=bit_depth, ceil=f"{ceiling:.1f}", u=u),
            t("ceil_line2", L, reason=reason),
            t("ceil_line3", L, cur=f"{cur_mbps:.1f}", u=u, status=line),
        ]
        if orig_video_mbps > 0:
            lines.append(t("ceil_line4", L, orig=f"{orig_video_mbps:.1f}", u=u))
        self.lbl_analyzer.config(text="\n".join(lines), bg=bg, fg=fg)

    def update_est_label(self):
        L = self.lang
        self.update_analyzer()
        if self.cur_file and self.cur_file in self.files:
            d = self.files[self.cur_file]
            cal_mbps = None
            cal_key = d.get("cal_key")
            br_kbps = parse_bitrate_kbps(self.v_br.get())
            res_idx = max(0, self.cb_res.current())
            cur_key = f"{br_kbps}|{self.v_pre.get()}|{res_idx}|{self.v_bit.get()}"
            if cal_key == cur_key:
                cal_mbps = d.get("cal_mbps")
            est_mb, ratio = estimate_size_mb(
                d.get("w", 1920), d.get("h", 1080), self.v_fps.get(), d.get("dur", 0),
                br_kbps, self.v_pre.get(), self.v_aud.get(), d.get("lossless_a", False), d.get("orig_mb", 0),
                res_idx, self.v_bit.get(), self.v_vf.get(), self.v_x265.get(), cal_mbps=cal_mbps)
            orig_mb = d.get("orig_mb", 0)
            if est_mb > 0 and orig_mb > 0:
                saved = max(0, round(orig_mb - est_mb))
                evr = t("evr_cal", L) if cal_mbps else t("evr_uncal", L)
                tag = t("est_cal_tag", L) if cal_mbps else ""
                mb_u = t("mb_unit", L)
                info = (f"📊 ~{int(est_mb)} {mb_u} ({evr}){tag}\n"
                        + t("est_line2", L, orig=int(orig_mb), u=mb_u, saved=saved, ratio=ratio))
                if not cal_mbps:
                    info += t("est_hint", L)
                self.lbl_prof_desc.config(text=info)
                return
        self.lbl_prof_desc.config(text=t("prof_desc_empty", L))

    def add_files(self):
        L = self.lang
        ps = filedialog.askopenfilenames(filetypes=[
            (t("dlg_video_files", L), "*.m2ts *.mts *.mpg *.mpeg *.vob *.avi *.mp4 *.mkv *.mov *.wmv"),
            (t("dlg_all_files", L), "*.*")
        ])
        if ps:
            self.ingest(ps)

    def add_folder(self):
        fld = filedialog.askdirectory()
        if not fld:
            return
        exts = (".m2ts", ".mts", ".mpg", ".mpeg", ".vob", ".avi", ".mp4", ".mkv", ".mov", ".wmv")
        ps = [os.path.join(r, fn) for r, _, fs in os.walk(fld) for fn in fs
              if fn.lower().endswith(exts) and "_HEVC" not in fn and "_test_" not in fn and "_clean" not in fn]
        if ps:
            self.ingest(ps)
    def ingest(self, paths):
        L = self.lang
        self.lbl_st.config(text=t("st_analyzing", L))
        self.root.update()
        for p in paths:
            p = os.path.normpath(p)
            if p in self.files:
                continue
            pr = probe_file(p)
            sig, draft, rep, lossless_a = analyze_probe(pr, L)
            dur = float(pr.get("format", {}).get("duration", 0))
            vs = next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
            self.files[p] = {
                "sig": sig, "rec": draft, "rep": rep, "lossless_a": lossless_a,
                "w": vs.get("width", 1920), "h": vs.get("height", 1080),
                "orig_mb": round(int(pr.get("format", {}).get("size", 0)) / 1048576, 1),
                "src_key": "src_wait", "st_key": "st_wait", "st_extra": "", "dur": dur, "chk": False
            }
            self.tree.insert("", tk.END, iid=p, values=("☐", os.path.basename(p), t("src_wait", L), "—", t("st_wait", L)))
        self.lbl_st.config(text=t("st_loaded", L, n=len(self.files)))
        items = self.tree.get_children()
        if items and not self.cur_file:
            self.tree.selection_set(items[0])
            self.on_select(None)

    def on_select(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        L = self.lang
        self.cur_file = sel[0]
        r = self.files[self.cur_file]["rec"]
        self.txt_rep.config(state=tk.NORMAL)
        self.txt_rep.delete("1.0", tk.END)
        self.txt_rep.insert(tk.END, self.files[self.cur_file]["rep"])
        self.txt_rep.config(state=tk.DISABLED)

        self.v_name.set(r.get("name", ""))
        self.v_vf.set(r.get("vf", ""))
        self.v_fps.set(r.get("fps", "30000/1001 (29.97 NTSC)"))
        self.v_pre.set(r.get("preset", "medium"))
        self.v_bit.set(r.get("bit_depth", "8bit"))
        self.v_aud.set(r.get("audio_mode", "auto"))
        self.v_x265.set(r.get("x265_params", ""))

        res_vals = get_res_options(L)
        res_idx = min(r.get("res_idx", 0), len(res_vals) - 1)
        self.v_res.set(res_vals[res_idx])

        br_kbps = r.get("br_kbps", 20000)
        mbps_val = int(br_kbps // 1000) if br_kbps % 1000 == 0 else round(br_kbps / 1000.0, 1)
        self.v_br.set(f"{mbps_val} {t('mbps_unit', L)}")

        enh_vals = get_enh_options(L)
        enh_idx = min(r.get("enh_idx", 0), len(enh_vals) - 1)
        self.v_enh.set(enh_vals[enh_idx])
        self.update_est_label()

    def on_dbl_click(self, _):
        sel = self.tree.selection()
        if sel:
            fp = sel[0]
            self.files[fp]["chk"] = not self.files[fp]["chk"]
            self.refresh_row(fp)

    def refresh_row(self, fp):
        L = self.lang
        d = self.files[fp]
        br_kbps = d["rec"].get("br_kbps", 25000)
        est_mb, _ = estimate_size_mb(
            d.get("w", 1920), d.get("h", 1080), d["rec"].get("fps", "24"), d.get("dur", 0),
            br_kbps, d["rec"].get("preset", "medium"), d["rec"].get("audio_mode", "auto"),
            d.get("lossless_a", False), d.get("orig_mb", 0),
            d["rec"].get("res_idx", 0), d["rec"].get("bit_depth", "8bit"),
            d["rec"].get("vf", ""), d["rec"].get("x265_params", ""))
        pad_mb = d["rec"].get("_pad_mb", 0)
        mb_u = t("mb_unit", L)
        pad_tag = f" ⚠️{int(pad_mb)}{mb_u}" if pad_mb > 0 else ""
        est_txt = f"~{int(est_mb)} {mb_u}{pad_tag}" if est_mb > 0 else (t("junk_short", L) if pad_mb > 0 else "—")
        st_txt = f"{t(d['st_key'], L)} {d.get('st_extra', '')}".strip()
        self.tree.item(fp, values=("☑" if d["chk"] else "☐", os.path.basename(fp), t(d["src_key"], L), est_txt, st_txt))

    def ui_rec(self):
        br_kbps = parse_bitrate_kbps(self.v_br.get())
        if br_kbps <= 0:
            br_kbps = 25000
        return {
            "name": self.v_name.get().strip(),
            "vf": self.v_vf.get().strip(),
            "fps": self.v_fps.get().split(" ")[0].strip(),
            "preset": self.v_pre.get().strip(),
            "bit_depth": self.v_bit.get().strip(),
            "audio_mode": self.v_aud.get().strip(),
            "x265_params": self.v_x265.get().strip(),
            "res_idx": max(0, self.cb_res.current()),
            "br_kbps": br_kbps,
            "enh_idx": max(0, self.cb_enh.current())
        }

    def apply_cur(self):
        if not self.cur_file:
            return
        rec = self.ui_rec()
        old = self.files[self.cur_file]["rec"]
        rec["_pad_mb"] = old.get("_pad_mb", 0)
        rec["_pad_pct"] = old.get("_pad_pct", 0)
        self.files[self.cur_file]["rec"] = rec
        self.files[self.cur_file]["chk"] = True
        self.files[self.cur_file]["src_key"] = "src_bitrate"
        self.files[self.cur_file]["st_key"] = "st_ready"
        self.files[self.cur_file]["st_extra"] = ""
        self.refresh_row(self.cur_file)

    def apply_all(self):
        if not self.files:
            return
        base_rec = self.ui_rec()
        keys = ("br_kbps", "preset", "bit_depth", "audio_mode", "x265_params", "res_idx", "enh_idx", "vf", "fps", "name")
        for fp, d in self.files.items():
            for k in keys:
                d["rec"][k] = base_rec.get(k, d["rec"].get(k))
            d["chk"] = True
            d["src_key"] = "src_bitrate"
            d["st_key"] = "st_ready"
            d["st_extra"] = ""
            self.refresh_row(fp)
        self.lbl_st.config(text=t("st_applied_all", self.lang, n=len(self.files)))

    def approve_all(self):
        for fp in self.files:
            self.files[fp]["chk"] = True
            if self.files[fp]["st_key"] == "st_wait":
                self.files[fp]["st_key"] = "st_ready"
            self.refresh_row(fp)

    def del_file(self):
        sel = self.tree.selection()
        if sel:
            fp = sel[0]
            self.tree.delete(fp)
            del self.files[fp]
            self.cur_file = None

    def clear_all(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        self.files.clear()
        self.cur_file = None

    def copy_ai(self):
        if not self.cur_file:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(t("ai_prompt", self.lang) + self.files[self.cur_file]["rep"])
        self.lbl_st.config(text=t("st_copied", self.lang))

    def clean_selected(self):
        if not self.cur_file or self.is_running:
            return
        L = self.lang
        fp = self.cur_file
        d = self.files[fp]
        pad_mb = d["rec"].get("_pad_mb", 0)
        if pad_mb <= 0:
            messagebox.showinfo(t("dlg_clean_title", L), t("dlg_no_junk", L))
            return
        if not messagebox.askyesno(t("dlg_clean_title", L), t("dlg_clean_ask", L, mb=pad_mb)):
            return
        base, _ = os.path.splitext(fp)
        out = f"{base}_clean.mkv"
        cmd = [get_bin("ffmpeg"), "-y", "-fflags", "+genpts+igndts", "-i", fp,
               "-map", "0", "-c", "copy", "-map_metadata", "0", out]
        self.lbl_st.config(text=t("st_remuxing", L, f=os.path.basename(fp)))

        def work():
            si = subprocess.STARTUPINFO() if os.name == "nt" else None
            if si:
                si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, encoding="utf-8", errors="replace", startupinfo=si)
            p.wait()
            if p.returncode == 0 and os.path.exists(out):
                new_mb = os.path.getsize(out) / 1048576.0
                old_mb = os.path.getsize(fp) / 1048576.0
                self.root.after(0, lambda: messagebox.showinfo(t("dlg_done_title", L),
                    t("dlg_clean_done", L, old=int(old_mb), new=int(new_mb), f=os.path.basename(out))))
                self.root.after(0, lambda: self.ingest([out]))
            else:
                self.root.after(0, lambda: messagebox.showerror(t("dlg_err_title", L), t("dlg_err_code", L, c=p.returncode)))

        threading.Thread(target=work, daemon=True).start()

    def build_cmd(self, inp, out, r, test=False, dur=0, lossless_a=False):
        if test and dur > 15:
            t_mid = min(30, int(dur * 0.25))
            pre = max(0, t_mid - 5)
            post = t_mid - pre
            cmd = [get_bin("ffmpeg"), "-y", "-fflags", "+genpts+igndts", "-ss", str(pre), "-i", inp, "-ss", str(post)]
        else:
            cmd = [get_bin("ffmpeg"), "-y", "-fflags", "+genpts+igndts", "-i", inp]
        if test:
            cmd.extend(["-t", "10"])
        am = r.get("audio_mode", "auto")
        if am == "auto":
            am = "both" if lossless_a else "aac"
        cmd.extend(["-map", "0:v:0"] + (
            ["-map", "0:a:0?", "-map", "0:a:0?"] if am == "both"
            else (["-map", "0:a:0?"] if am in ("aac", "opus") else [])))
        vf_parts = []
        if r.get("vf"):
            vf_parts.append(r["vf"])
        res_idx = r.get("res_idx", 0)
        heights = {1: 2160, 2: 1440, 3: 1080, 4: 720, 5: 480}
        boxes = {6: (3840, 2160), 7: (1920, 1080), 8: (1280, 720)}
        if res_idx in heights:
            vf_parts.append(f"scale=-2:{heights[res_idx]}:flags=spline,setsar=1:1")
        elif res_idx in boxes:
            tw, th = boxes[res_idx]
            vf_parts.append(f"scale={tw}:{th}:force_original_aspect_ratio=decrease:flags=spline,scale=trunc(iw/2)*2:trunc(ih/2)*2,setsar=1:1")
        enh_idx = r.get("enh_idx", 0)
        if 0 <= enh_idx < len(ENHANCE_FILTERS) and ENHANCE_FILTERS[enh_idx]:
            vf_parts.append(ENHANCE_FILTERS[enh_idx])
        if r.get("fps"):
            vf_parts.append(f"fps={r['fps'].split()[0].strip()}")
        if vf_parts:
            cmd.extend(["-vf", ",".join(vf_parts)])
        pix_fmt = "yuv420p10le" if r.get("bit_depth") == "10bit" else "yuv420p"
        br_kbps = r.get("br_kbps", 20000)
        if br_kbps <= 0:
            br_kbps = 25000
        cmd.extend(["-c:v", "libx265", "-b:v", f"{br_kbps}k",
                    "-maxrate", f"{int(br_kbps * 1.5)}k", "-bufsize", f"{br_kbps * 2}k",
                    "-preset", r.get("preset", "medium"), "-pix_fmt", pix_fmt,
                    "-tag:v", "hvc1", "-fps_mode", "passthrough"])
        if r.get("x265_params"):
            cmd.extend(["-x265-params", r["x265_params"]])
        if am == "both":
            cmd.extend(["-c:a:0", "aac", "-b:a:0", "320k", "-metadata:s:a:0", "title=AAC 320k",
                        "-c:a:1", "libopus", "-b:a:1", "256k", "-metadata:s:a:1", "title=Opus 256k"])
        elif am == "aac":
            cmd.extend(["-c:a", "aac", "-b:a", "320k", "-metadata:s:a:0", "title=AAC 320k"])
        elif am == "opus":
            cmd.extend(["-c:a", "libopus", "-b:a", "256k", "-metadata:s:a:0", "title=Opus 256k"])
        return cmd + ["-movflags", "+faststart", out]

    def run_test(self):
        if self.is_running or not self.cur_file:
            return
        self.apply_cur()
        fp = self.cur_file
        d = self.files[fp]
        out = self.out_name(fp, d["rec"]).replace("_HEVC.mp4", "_test_10s.mp4")
        cmd = self.build_cmd(fp, out, d["rec"], True, d["dur"], d.get("lossless_a", False))
        threading.Thread(target=self.worker, args=([(fp, out, cmd, 10.0)], True), daemon=True).start()

    def start_queue(self):
        if self.is_running:
            return
        tasks = []
        for fp, d in self.files.items():
            if not d["chk"]:
                continue
            out = self.out_name(fp, d["rec"])
            tasks.append((fp, out, self.build_cmd(fp, out, d["rec"], False, d["dur"], d.get("lossless_a", False)), d["dur"]))
        if not tasks:
            messagebox.showwarning(t("dlg_empty_q_title", self.lang), t("dlg_empty_q_msg", self.lang))
            return
        threading.Thread(target=self.worker, args=(tasks, False), daemon=True).start()

    def stop_queue(self):
        self.stop_flag = True
        if self.proc:
            try:
                self.proc.terminate()
            except Exception:
                pass

    def worker(self, tasks, test):
        self.is_running, self.stop_flag = True, False
        self.root.after(0, lambda: (self.btn_start.config(state=tk.DISABLED), self.btn_stop.config(state=tk.NORMAL)))
        si = subprocess.STARTUPINFO() if os.name == "nt" else None
        if si:
            si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        total = len(tasks)
        for idx, (fp, out, cmd, dur) in enumerate(tasks, 1):
            if self.stop_flag:
                break
            self.root.after(0, lambda: self.prog.set(0))
            self.files[fp]["st_key"] = "st_test" if test else "st_running"
            self.files[fp]["st_extra"] = "" if test else f"{idx}/{total}"
            self.root.after(0, lambda f=fp: (write_file_log(f"START: {os.path.basename(f)}"), self.refresh_row(f)))
            self.root.after(0, lambda o=out, c=cmd: (write_file_log(f"OUT: {os.path.basename(o)} | CMD: {' '.join(c)}"),
                                                     self.txt_log.insert(tk.END, f"\n>>> {os.path.basename(o)}\n"),
                                                     self.txt_log.see(tk.END)))
            self.proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                         text=True, encoding="utf-8", errors="replace", startupinfo=si)
            for line in self.proc.stdout:
                line = line.strip()
                if "frame=" in line and "time=" in line:
                    pct_val = None
                    try:
                        tp = line.split("time=")[1].split(" ")[0].split(":")
                        if len(tp) == 3:
                            h, m, s = map(float, tp)
                            if dur > 0:
                                pct_val = min(100.0, ((h * 3600 + m * 60 + s) / dur) * 100)
                    except Exception:
                        pct_val = None
                    ptxt = f" ({pct_val:.1f}%)" if pct_val is not None else ""
                    self.root.after(0, lambda l=line, pt=ptxt, i=idx, n=total: self.lbl_st.config(text=f"[{i}/{n}]{pt} {l}"))
                    if pct_val is not None:
                        self.root.after(0, lambda p=pct_val: self.prog.set(p))
                elif "error" in line.lower():
                    self.root.after(0, lambda l=line: (self.txt_log.insert(tk.END, l + "\n"), self.txt_log.see(tk.END)))
            self.proc.wait()
            if test and not self.stop_flag and self.proc.returncode == 0 and os.path.exists(out):
                try:
                    sz_mb = os.path.getsize(out) / 1048576.0
                    d = self.files[fp]
                    rec = d["rec"]
                    am = ("both" if d.get("lossless_a") else "aac") if rec.get("audio_mode", "auto") == "auto" else rec.get("audio_mode")
                    a_test = 0.540 if am == "both" else (0.305 if am == "aac" else (0.235 if am == "opus" else 0.0))
                    total_mbps = (sz_mb * 8.0) / 10.0
                    v_actual = max(0.05, total_mbps - a_test)
                    d["cal_key"] = f"{rec.get('br_kbps', 25000)}|{rec.get('preset', 'medium')}|{rec.get('res_idx', 0)}|{rec.get('bit_depth', '8bit')}"
                    d["cal_mbps"] = round(v_actual, 3)
                except Exception:
                    pass
            if self.stop_flag:
                self.files[fp]["st_key"] = "st_aborted"
                self.files[fp]["st_extra"] = ""
            elif self.proc.returncode == 0:
                self.files[fp]["st_key"] = "st_test_ok" if test else "st_done"
                self.files[fp]["st_extra"] = ""
            else:
                self.files[fp]["st_key"] = "st_error"
                self.files[fp]["st_extra"] = str(self.proc.returncode)
            self.root.after(0, lambda f=fp: (write_file_log(f"FINISH: {os.path.basename(f)} -> {self.files[f]['st_key']}"), self.refresh_row(f)))
        self.is_running, self.proc = False, None
        self.root.after(0, lambda: (self.btn_start.config(state=tk.NORMAL), self.btn_stop.config(state=tk.DISABLED),
                                    self.prog.set(0), self.lbl_st.config(text=t("st_finished", self.lang))))
        if test and not self.stop_flag and os.path.exists(tasks[0][1]) and os.name == "nt":
            self.root.after(0, lambda p=tasks[0][1]: os.startfile(p))


if __name__ == "__main__":
    root = tk.Tk()
    HevcArchiveApp(root)
    root.mainloop()






