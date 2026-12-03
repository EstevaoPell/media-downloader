# Instruções do Projeto Media Downloader

- **Stack:** Python 3, `customtkinter` para GUI, `yt-dlp` e `ffmpeg` via `subprocess`.
- **Empacotamento (PyInstaller):** Sempre preservar a lógica `getattr(sys, "frozen", False)` e `sys._MEIPASS` para localizar `yt-dlp.exe` e `ffmpeg.exe` embutidos, além de `STARTUPINFO` com `STARTF_USESHOWWINDOW` no Windows para não abrir consoles secundários.
- **Codecs:** Manter `-S "vcodec:h264,res,acodec:m4a"` para MP4 (compatibilidade nativa com Windows) e `--audio-format vorbis` para OGG.
- **Conformidade Legal:** Nunca adicionar funcionalidades para burlar DRM, nem incluir links ou títulos de mídias protegidas por direitos autorais nos exemplos, testes ou documentação.
- **Idioma:** Interface do usuário, comentários e documentação em Português (pt-BR).