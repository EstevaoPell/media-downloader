# Media Downloader

Aplicação desktop para Windows desenvolvida em Python com interface gráfica (`CustomTkinter`) que utiliza `yt-dlp` e `FFmpeg` para baixar e converter mídias em **MP4 (H.264/AAC)**, **MP3** ou **OGG Vorbis**.

O aplicativo possui suporte a **Português (Brasil)** e **Inglês (Estados Unidos)**. Clique no ícone da bandeira brasileira 🇧🇷 ou dos Estados Unidos 🇺🇸 para trocar o idioma.

## Download (Executável Pronto)

1. Acesse a seção **Releases** no menu lateral direito desta página.
2. Baixe o arquivo **`MediaDownloader.exe`** da versão mais recente.
3. Execute o programa, cole o link desejado, escolha a pasta de destino e o formato de saída.
4. Use os ícones 🇧🇷 ou 🇺🇸 para alterar o idioma.

> **Nota:** Como o executável não possui certificado digital comercial, o Windows SmartScreen pode exibir um aviso na primeira execução. Clique em **Mais informações** > **Executar assim mesmo**.

## Isenção de Responsabilidade (Disclaimer)

- Este software é apenas uma interface gráfica (*wrapper*) local que automatiza comandos para as ferramentas públicas `yt-dlp` e `FFmpeg`.
- Este projeto **não hospeda, indexa, armazena nem distribui** arquivos de áudio ou vídeo.
- Esta ferramenta **não contorna nem remove** mecanismos de proteção digital (DRM).
- O uso deste programa destina-se exclusivamente ao download de mídias de autoria própria, em domínio público, sob licenças Creative Commons ou com autorização expressa do detentor dos direitos. O usuário é o único responsável por cumprir os Termos de Serviço das plataformas e a legislação de direitos autorais vigente.

## Executando via Código-Fonte

Caso prefira rodar diretamente pelo Python (requer `yt-dlp` e `ffmpeg` instalados no `PATH` do sistema):

```bash
pip install -r requirements.txt
python downloader.py
```

## Licenças

Os avisos completos dos componentes de terceiros estão em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Esta distribuição inclui FFmpeg, yt-dlp, CustomTkinter, PyInstaller, Python e dependências relacionadas.

Ao distribuir o executável, mantenha o arquivo `LICENSE`, os avisos de terceiros e os caminhos para o código-fonte correspondente dos componentes GPL.

---

# Media Downloader (English)

Desktop application for Windows developed in Python with a `CustomTkinter` graphical interface. It uses `yt-dlp` and `FFmpeg` to download and convert media to **MP4 (H.264/AAC)**, **MP3**, or **OGG Vorbis**.

The application supports **Brazilian Portuguese** and **United States English**. Click the Brazilian flag 🇧🇷 or the United States flag 🇺🇸 to change the language.

## Download (Ready-to-Use Executable)

1. Open the **Releases** section on the right side of this page.
2. Download **`MediaDownloader.exe`** from the latest release.
3. Run the program, paste the media link, select the destination folder and output format.
4. Use the 🇧🇷 or 🇺🇸 icons to change the language.

> **Note:** Because the executable does not have a commercial digital certificate, Windows SmartScreen may display a warning on the first run. Click **More info** > **Run anyway**.

## Disclaimer

- This software is only a local graphical wrapper that automates commands for the public `yt-dlp` and `FFmpeg` tools.
- This project **does not host, index, store, or distribute** audio or video files.
- This tool **does not bypass or remove** digital protection mechanisms (DRM).
- Use of this application is intended only for downloading media you own, media in the public domain, Creative Commons media, or media with explicit authorization from the copyright holder. The user is solely responsible for complying with platform terms of service and applicable copyright laws.

## Licenses

Third-party license notices are maintained in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The distributed executable includes FFmpeg, yt-dlp, CustomTkinter and PyInstaller components.

## Running from Source

If you prefer to run directly from Python (requires `yt-dlp` and `ffmpeg` installed in the system `PATH`):

```bash
pip install -r requirements.txt
python downloader.py
```