import os
import subprocess
import sys
import threading
from tkinter import filedialog
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

TEXTOS = {
    "pt-BR": {
        "subtitulo": "Baixe vídeos e áudios em MP4, MP3 ou OGG",
        "link": "LINK DA MÍDIA",
        "placeholder": "Cole o link aqui...",
        "colar": "Colar",
        "pasta": "Pasta de destino",
        "alterar": "Alterar",
        "formato": "Formato de saída",
        "mp4": "MP4 (Vídeo + Som)",
        "mp3": "MP3 (Áudio)",
        "ogg": "OGG (Vorbis)",
        "baixar": "BAIXAR AGORA",
        "baixando": "Baixando...",
        "pronto": "Pronto para baixar.",
        "conectando": "Conectando e processando mídia... Aguarde.",
        "link_invalido": "Por favor, cole um link válido primeiro.",
        "concluido": "Concluído com sucesso! Salvo em:",
        "erro": "Erro no download.",
    },
    "en-US": {
        "subtitulo": "Download videos and audio in MP4, MP3 or OGG",
        "link": "MEDIA LINK",
        "placeholder": "Paste the link here...",
        "colar": "Paste",
        "pasta": "Destination folder",
        "alterar": "Change",
        "formato": "Output format",
        "mp4": "MP4 (Video + Audio)",
        "mp3": "MP3 (Audio)",
        "ogg": "OGG (Vorbis)",
        "baixar": "DOWNLOAD NOW",
        "baixando": "Downloading...",
        "pronto": "Ready to download.",
        "conectando": "Connecting and processing media... Please wait.",
        "link_invalido": "Please paste a valid link first.",
        "concluido": "Download completed successfully! Saved to:",
        "erro": "Download error.",
    },
}


def get_bin_dir():
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


class MediaDownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Media Downloader")
        self.geometry("680x610")
        self.resizable(False, False)
        self.idioma = "pt-BR"

        self.bin_dir = get_bin_dir()
        self.icon_path = os.path.join(self.bin_dir, "icon.ico")
        if os.path.exists(self.icon_path):
            self.iconbitmap(self.icon_path)
        self.yt_dlp = (
            os.path.join(self.bin_dir, "yt-dlp.exe")
            if getattr(sys, "frozen", False)
            else "yt-dlp"
        )
        self.save_dir = os.getcwd()
        self.status_mode = "pronto"
        self.status_erro = ""

        self._build_ui()

    def _build_ui(self):
        self.configure(fg_color="#111827")

        cabecalho = ctk.CTkFrame(
            self, fg_color="#111827", corner_radius=0
        )
        cabecalho.pack(fill="x", padx=36, pady=(26, 18))

        simbolo = ctk.CTkFrame(
            cabecalho,
            width=54,
            height=54,
            fg_color="#478FFA",
            corner_radius=16,
        )
        simbolo.pack(side="left")
        simbolo.pack_propagate(False)
        ctk.CTkLabel(
            simbolo,
            text="↓",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color="#FFFFFF",
        ).pack(expand=True)

        textos = ctk.CTkFrame(cabecalho, fg_color="transparent")
        textos.pack(side="left", padx=(14, 0), pady=2)
        ctk.CTkLabel(
            textos,
            text="Media Downloader",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#F8FAFC",
        ).pack(anchor="w")
        self.lbl_subtitulo = ctk.CTkLabel(
            textos,
            text=TEXTOS[self.idioma]["subtitulo"],
            font=ctk.CTkFont(size=13),
            text_color="#94A3B8",
        )
        self.lbl_subtitulo.pack(anchor="w", pady=(3, 0))

        idiomas = ctk.CTkFrame(cabecalho, fg_color="transparent")
        idiomas.pack(side="right")
        self.btn_pt = ctk.CTkButton(
            idiomas,
            text="🇧🇷",
            width=46,
            height=40,
            corner_radius=10,
            fg_color="#478FFA",
            hover_color="#3B82F6",
            font=ctk.CTkFont(size=20),
            command=lambda: self.alterar_idioma("pt-BR"),
        )
        self.btn_pt.pack(side="left", padx=(0, 6))
        self.btn_en = ctk.CTkButton(
            idiomas,
            text="🇺🇸",
            width=46,
            height=40,
            corner_radius=10,
            fg_color="#334155",
            hover_color="#475569",
            font=ctk.CTkFont(size=20),
            command=lambda: self.alterar_idioma("en-US"),
        )
        self.btn_en.pack(side="left")

        card_link = ctk.CTkFrame(
            self, fg_color="#1F2937", corner_radius=18, border_width=1,
            border_color="#334155",
        )
        card_link.pack(fill="x", padx=36, pady=(0, 14))

        self.lbl_link = ctk.CTkLabel(
            card_link,
            text=TEXTOS[self.idioma]["link"],
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#93C5FD",
        )
        self.lbl_link.pack(anchor="w", padx=20, pady=(16, 8))

        frame_url = ctk.CTkFrame(card_link, fg_color="transparent")
        frame_url.pack(fill="x", padx=20, pady=(0, 18))
        self.entry_url = ctk.CTkEntry(
            frame_url,
            placeholder_text=TEXTOS[self.idioma]["placeholder"],
            height=44,
            fg_color="#111827",
            border_color="#475569",
            border_width=1,
            text_color="#F8FAFC",
            placeholder_text_color="#64748B",
        )
        self.entry_url.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.btn_paste = ctk.CTkButton(
            frame_url,
            text=TEXTOS[self.idioma]["colar"],
            width=82,
            height=44,
            corner_radius=10,
            fg_color="#334155",
            hover_color="#475569",
            command=self.colar_link,
        )
        self.btn_paste.pack(side="right")

        card_destino = ctk.CTkFrame(
            self, fg_color="#1F2937", corner_radius=18, border_width=1,
            border_color="#334155",
        )
        card_destino.pack(fill="x", padx=36, pady=(0, 14))
        self.lbl_pasta = ctk.CTkLabel(
            card_destino,
            text=TEXTOS[self.idioma]["pasta"],
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#CBD5E1",
        )
        self.lbl_pasta.pack(anchor="w", padx=20, pady=(14, 6))

        frame_dir = ctk.CTkFrame(card_destino, fg_color="transparent")
        frame_dir.pack(fill="x", padx=20, pady=(0, 14))
        self.lbl_dir = ctk.CTkLabel(
            frame_dir,
            text=f"{self.save_dir}",
            font=ctk.CTkFont(size=12),
            text_color="#94A3B8",
            anchor="w",
        )
        self.lbl_dir.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.btn_dir = ctk.CTkButton(
            frame_dir,
            text=TEXTOS[self.idioma]["alterar"],
            width=82,
            height=36,
            corner_radius=10,
            fg_color="#334155",
            hover_color="#475569",
            command=self.escolher_pasta,
        )
        self.btn_dir.pack(side="right")

        card_formato = ctk.CTkFrame(
            self, fg_color="#1F2937", corner_radius=18, border_width=1,
            border_color="#334155",
        )
        card_formato.pack(fill="x", padx=36, pady=(0, 14))
        self.lbl_formato = ctk.CTkLabel(
            card_formato,
            text=TEXTOS[self.idioma]["formato"],
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#CBD5E1",
        )
        self.lbl_formato.pack(anchor="w", padx=20, pady=(14, 8))
        self.formato_var = ctk.StringVar(value="MP4")
        self.seg_formato = ctk.CTkSegmentedButton(
            card_formato,
            values=[
                TEXTOS[self.idioma]["mp4"],
                TEXTOS[self.idioma]["mp3"],
                TEXTOS[self.idioma]["ogg"],
            ],
            variable=self.formato_var,
            height=42,
            corner_radius=10,
            selected_color="#478FFA",
            selected_hover_color="#3B82F6",
            unselected_color="#111827",
            unselected_hover_color="#1E293B",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.seg_formato.set("MP4 (Vídeo + Som)")
        self.seg_formato.pack(fill="x", padx=20, pady=(0, 16))

        self.btn_download = ctk.CTkButton(
            self,
            text=TEXTOS[self.idioma]["baixar"],
            height=50,
            corner_radius=12,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#478FFA",
            hover_color="#3B82F6",
            command=self.iniciar_download,
        )
        self.btn_download.pack(fill="x", padx=36, pady=(2, 12))

        self.progress = ctk.CTkProgressBar(
            self,
            mode="indeterminate",
            height=8,
            corner_radius=4,
            fg_color="#1F2937",
            progress_color="#478FFA",
        )
        self.progress.pack(fill="x", padx=36, pady=(0, 8))
        self.progress.set(0)

        self.lbl_status = ctk.CTkLabel(
            self,
            text=TEXTOS[self.idioma]["pronto"],
            font=ctk.CTkFont(size=12),
            text_color="#94A3B8",
            wraplength=600,
        )
        self.lbl_status.pack(pady=(2, 10))

    def alterar_idioma(self, idioma):
        if idioma not in TEXTOS:
            return

        formato_atual = self.formato_var.get()
        if "MP3" in formato_atual:
            formato_atual = "mp3"
        elif "OGG" in formato_atual:
            formato_atual = "ogg"
        else:
            formato_atual = "mp4"

        self.idioma = idioma
        textos = TEXTOS[idioma]
        self.lbl_subtitulo.configure(text=textos["subtitulo"])
        self.lbl_link.configure(text=textos["link"])
        self.entry_url.configure(placeholder_text=textos["placeholder"])
        self.btn_paste.configure(text=textos["colar"])
        self.lbl_pasta.configure(text=textos["pasta"])
        self.btn_dir.configure(text=textos["alterar"])
        self.lbl_formato.configure(text=textos["formato"])

        valores = [textos["mp4"], textos["mp3"], textos["ogg"]]
        self.seg_formato.configure(values=valores)
        self.seg_formato.set(valores[{"mp4": 0, "mp3": 1, "ogg": 2}[formato_atual]])

        if self.btn_download.cget("state") == "disabled":
            self.btn_download.configure(text=textos["baixando"])
        else:
            self.btn_download.configure(text=textos["baixar"])

        cor_pt = "#478FFA" if idioma == "pt-BR" else "#334155"
        cor_en = "#478FFA" if idioma == "en-US" else "#334155"
        self.btn_pt.configure(fg_color=cor_pt)
        self.btn_en.configure(fg_color=cor_en)

        if self.status_mode == "pronto":
            self.lbl_status.configure(text=textos["pronto"], text_color="#94A3B8")
        elif self.status_mode == "conectando":
            self.lbl_status.configure(text=textos["conectando"], text_color="#4dabf7")
        elif self.status_mode == "concluido":
            self.lbl_status.configure(
                text=f"{textos['concluido']} {self.save_dir}",
                text_color="#51cf66",
            )
        elif self.status_mode == "erro":
            msg = f"{textos['erro']} {self.status_erro}".strip()
            self.lbl_status.configure(text=msg, text_color="#ff6b6b")
        elif self.status_mode == "link_invalido":
            self.lbl_status.configure(
                text=textos["link_invalido"],
                text_color="#ff6b6b",
            )

    def colar_link(self):
        try:
            texto = self.clipboard_get().strip()
            self.entry_url.delete(0, "end")
            self.entry_url.insert(0, texto)
        except Exception:
            pass

    def escolher_pasta(self):
        pasta = filedialog.askdirectory(initialdir=self.save_dir)
        if pasta:
            self.save_dir = os.path.normpath(pasta)
            self.lbl_dir.configure(text=self.save_dir)

    def iniciar_download(self):
        url = self.entry_url.get().strip()
        if not url:
            self.status_mode = "link_invalido"
            self.status_erro = ""
            self.lbl_status.configure(
                text=TEXTOS[self.idioma]["link_invalido"], text_color="#ff6b6b"
            )
            return

        self.status_mode = "conectando"
        self.status_erro = ""
        self.btn_download.configure(
            state="disabled",
            text=TEXTOS[self.idioma]["baixando"],
        )
        self.lbl_status.configure(
            text=TEXTOS[self.idioma]["conectando"], text_color="#4dabf7"
        )
        self.progress.start()

        thread = threading.Thread(
            target=self._executar_ytdlp, args=(url, self.formato_var.get()), daemon=True
        )
        thread.start()

    def _executar_ytdlp(self, url, formato):
        base_cmd = [self.yt_dlp, "--no-playlist", "-P", self.save_dir]
        if getattr(sys, "frozen", False):
            base_cmd += ["--ffmpeg-location", self.bin_dir]

        if "MP4" in formato:
            cmd = base_cmd + [
                "-S",
                "vcodec:h264,res,acodec:m4a",
                "--merge-output-format",
                "mp4",
                "-o",
                "%(title)s.%(ext)s",
                url,
            ]
        elif "MP3" in formato:
            cmd = base_cmd + [
                "-x",
                "--audio-format",
                "mp3",
                "--audio-quality",
                "0",
                "-o",
                "%(title)s.%(ext)s",
                url,
            ]
        else:
            cmd = base_cmd + [
                "-x",
                "--audio-format",
                "vorbis",
                "--audio-quality",
                "0",
                "-o",
                "%(title)s.%(ext)s",
                url,
            ]

        # Oculta qualquer janela preta secundaria do yt-dlp/ffmpeg no Windows
        startupinfo = None
        if os.name == "nt":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        try:
            resultado = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                startupinfo=startupinfo,
            )
            self.after(0, self._finalizar_download, resultado.returncode == 0)
        except Exception as e:
            self.after(0, self._finalizar_download, False, str(e))

    def _finalizar_download(self, sucesso, erro=""):
        self.progress.stop()
        self.progress.set(1 if sucesso else 0)
        self.btn_download.configure(
            state="normal",
            text=TEXTOS[self.idioma]["baixar"],
        )

        if sucesso:
            self.status_mode = "concluido"
            self.lbl_status.configure(
                text=f"{TEXTOS[self.idioma]['concluido']} {self.save_dir}",
                text_color="#51cf66",
            )
            self.entry_url.delete(0, "end")
        else:
            self.status_mode = "erro"
            self.status_erro = erro
            msg = f"{TEXTOS[self.idioma]['erro']} {erro}".strip()
            self.lbl_status.configure(text=msg, text_color="#ff6b6b")


if __name__ == "__main__":
    app = MediaDownloaderApp()
    app.mainloop()