# Avisos de Software de Terceiros (Third-Party Notices)

O executável distribuído nas *Releases* deste projeto empacota os seguintes componentes:

## 1. FFmpeg

- **Versão distribuída:** FFmpeg 9.1
- **Compilação:** Gyan.dev FFmpeg Builds, `ffmpeg-9.1-full_build-www.gyan.dev`
- **Licença:** GNU General Public License, versões 2 ou posterior (GPL-2.0-or-later). A compilação foi construída com `--enable-gpl --enable-version3`.
- **Código-fonte correspondente:** https://github.com/FFmpeg/FFmpeg/commit/74e4393595
- **Arquivo do código-fonte correspondente desta distribuição:** `MediaDownloader-Source/ffmpeg-9.1-source-74e4393595.zip`
- **Página da compilação:** https://www.gyan.dev/ffmpeg/builds/
- **Nota:** A compilação foi incluída sem modificações conhecidas pelo projeto. O FFmpeg é fornecido sem garantias.

## 2. yt-dlp

- **Versão distribuída:** 2026.11.23
- **Repositório:** https://github.com/yt-dlp/yt-dlp
- **Código-fonte desta versão:** https://github.com/yt-dlp/yt-dlp/tree/2026.11.23
- **Licença:** The Unlicense (Domínio Público)
- O binário é fornecido sem garantias.

## 3. CustomTkinter

- **Versão usada na compilação:** 6.0.0
- **Repositório:** https://github.com/TomSchimansky/CustomTkinter
- **Licença:** MIT License

```
MIT License

Copyright (c) 2023 Tom Schimansky

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 4. PyInstaller

- **Versão usada na compilação:** 6.22.3
- **Repositório:** https://github.com/pyinstaller/pyinstaller
- **Licença:** GNU General Public License v2.0 ou posterior para o PyInstaller.
- **Exceção de bootloader:** os bootloaders e arquivos relacionados do PyInstaller podem ser incorporados em executáveis compostos e distribuídos sem restrições adicionais decorrentes do GPL.
- **Licença oficial:** https://github.com/pyinstaller/pyinstaller/blob/develop/COPYING.txt

## 5. Python e componentes empacotados

- **Python:** 3.12.10
- **Licença:** Python Software Foundation License
- **Informações oficiais:** https://docs.python.org/3/license.html
- **Tk/Tcl:** componentes do ambiente Python/Tk são fornecidos com suas respectivas licenças BSD/Tcl.
- **Pillow:** licença HPND/PIL; utilizado na geração do ícone e pelos hooks do PyInstaller.
- **NumPy:** licença BSD-3-Clause; pode ser incluído pelos hooks utilizados pelo empacotador.
- **darkdetect:** licença BSD-3-Clause.
- **packaging:** licença BSD.
- **typing_extensions:** licença Python Software Foundation License.
- **Licenças oficiais:** https://github.com/python-pillow/Pillow/blob/main/LICENSE
- **Licenças oficiais do NumPy:** https://numpy.org/doc/stable/license.html

## 6. Licença do projeto

Este projeto declara a GNU General Public License v3.0 no arquivo `LICENSE`. Os arquivos originais deste repositório podem ser distribuídos e modificados sob os termos dessa licença.

## Corresponding source e GPL

O código-fonte deste projeto está disponível no repositório. Ao distribuir o executável, disponibilize também o código-fonte correspondente dos componentes GPL usados, incluindo as modificações e os scripts/configurações necessários para reproduzir a compilação, pelos mesmos meios ou por oferta escrita válida.

Os binários distribuídos devem incluir uma cópia de:

- GNU General Public License v3.0 deste projeto;
- avisos de copyright e licença do FFmpeg;
- licença MIT completa do CustomTkinter;
- avisos de licença do PyInstaller e Python;
- licença The Unlicense do yt-dlp.