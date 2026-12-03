# 🎬 2026 HEVC Converter by Fegorovna (`2026_HEVC_Converter_by_Fegorovna.exe`)
**Autor:** Fegorovna *(Audio Tools Musicbrainz & Discogs Data)* | **Data:** 2 de dezembro de 2026  
**Idiomas da interface (10):** 🇬🇧 English, 🇷🇺 Русский, 🇫🇷 Français, 🇩🇪 Deutsch, 🇪🇸 Español, 🇮🇹 Italiano, 🇵🇹 Português, 🇨🇳 中文, 🇯🇵 日本語, 🇸🇦 العربية

Uma elegante interface gráfica multilíngue para conversão de vídeo em lote para **HEVC (H.265 / libx265)** baseada no FFmpeg. Projetada especificamente para arquivamento de vídeo de alta qualidade, cálculo inteligente de bitrate e limpeza de contêineres.

### 🔥 Principais recursos
* **Analisador de teto de bitrate (BPP):** Calcula automaticamente o limite ideal de bitrate com base na resolução, FPS e profundidade de cor (🟢 abaixo do teto / 🟡 ideal / 🔴 excesso).
* **Teste de calibração de 10 segundos:** Codifica uma amostra de 10 segundos do meio do vídeo para prever o tamanho final do arquivo com precisão de **±5%**.
* **Limpeza de contêiner (`Remux 1:1`):** Detecta bytes de preenchimento desperdiçados (`padding`) dentro dos arquivos e faz o remux em segundos sem recodificar.
* **Gerenciamento inteligente de áudio:** Detecta automaticamente faixas de áudio sem perdas (FLAC, TrueHD, DTS-HD MA) e gera duas faixas (`AAC 320k + Opus 256k`), ou uma única faixa `AAC 320k` para fontes com perdas.
* **Desentrelaçamento e Upscale:** Detecta automaticamente vídeos entrelaçados (`25i → 50p` via `bwdif`), estabiliza CFR e inclui predefinições de nitidez (`unsharp`) e redução de ruído (`hqdn3d`) para DVDs/VHS antigos.
* **Banco de filtros personalizados (`filters_db.json`):** Gerenciador integrado para salvar e aplicar cadeias `-vf` do FFmpeg personalizadas com um clique.
* **10 idiomas instantâneos:** Troca imediata do idioma da interface com salvamento automático das preferências.

### 🚀 Início rápido
1. Adicione arquivos de vídeo ou uma pasta inteira (`MKV`, `MP4`, `AVI`, `M2TS`, `VOB`, etc.).
2. Escolha seu bitrate (guiado pelo Indicador de Teto), predefinição (`slow`/`medium`) e profundidade de cor (`10-bit` recomendado para arquivamento).
3. Clique em **Aplicar ao arquivo** (ou **Aplicar a TODOS**).
4. Execute o **Teste 10 seg** para verificar a qualidade visual e calibrar a estimativa de tamanho.
5. Marque os arquivos que deseja codificar (`☑`) e clique em **🚀 INICIAR FILA**.

### ⚙️ Perfil x265 padrão
Ajustado para máxima retenção de detalhes sem suavização artificial (`no-sao=1:deblock=-1,-1:aq-mode=2:aq-strength=0.8:psy-rd=1.8:psy-rdoq=1.0:qcomp=0.70`) com marcação automática do espaço de cor (`BT.709` / `BT.601`).

---

📖 **Guia completo do usuário:** Veja `2026_HEVC_Converter_by_Fegorovna_ENG.MD` *(incluído no pacote)*.
