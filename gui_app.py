# gui_app.py
import tkinter as tk
from tkinter import messagebox
from data_game import ASCII_MONSTERS
from game_logic import GameEngine


class DungeonCrawlerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ALT 2: The RPG Dungeon Crawler")
        self.root.geometry("620x680")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        self.engine = None
        self.tampilkan_layar_awal()

    def bersihkan_layar(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==========================================
    # LAYAR 1: INPUT NAMA HERO
    # ==========================================
    def tampilkan_layar_awal(self):
        self.bersihkan_layar()

        tk.Label(
            self.root, text="[ THE RPG DUNGEON CRAWLER ]",
            font=("Consolas", 18, "bold"), fg="#f9e2af", bg="#1e1e2e"
        ).pack(pady=(80, 10))

        tk.Label(
            self.root, text="Text-Based Battle & Loot System",
            font=("Consolas", 11), fg="#cdd6f4", bg="#1e1e2e"
        ).pack(pady=(0, 40))

        tk.Label(
            self.root, text="Masukkan Nama Hero:",
            font=("Consolas", 12), fg="#a6adc8", bg="#1e1e2e"
        ).pack(pady=5)

        self.entry_nama = tk.Entry(
            self.root, font=("Consolas", 14), justify="center",
            bg="#313244", fg="#ffffff", insertbackground="white", width=25
        )
        self.entry_nama.pack(pady=10)
        self.entry_nama.focus()

        # Bisa tekan Enter untuk mulai
        self.entry_nama.bind("<Return>", lambda event: self.mulai_game())

        tk.Button(
            self.root, text="MULAI PETUALANGAN", font=("Consolas", 12, "bold"),
            bg="#a6e3a1", fg="#11111b", padx=20, pady=10, cursor="hand2",
            command=self.mulai_game
        ).pack(pady=20)

    def mulai_game(self):
        nama = self.entry_nama.get()
        self.engine = GameEngine(nama)
        self.tampilkan_layar_battle()

    # ==========================================
    # LAYAR 2: ARENA PERTARUNGAN & ANIMASI ASCII
    # ==========================================
    def tampilkan_layar_battle(self):
        self.bersihkan_layar()

        self.lbl_stage = tk.Label(
            self.root, text="", font=("Consolas", 14, "bold"),
            fg="#f38ba8", bg="#1e1e2e"
        )
        self.lbl_stage.pack(pady=(15, 5))

        # Layar Visual ASCII
        self.lbl_ascii = tk.Label(
            self.root, text="", font=("Consolas", 11, "bold"),
            fg="#89b4fa", bg="#11111b", width=55, height=13, relief="sunken"
        )
        self.lbl_ascii.pack(pady=10)

        # Panel Statistik Hero & Monster
        frame_stats = tk.Frame(self.root, bg="#313244", padx=15, pady=10)
        frame_stats.pack(fill="x", padx=30, pady=5)

        self.lbl_hero_stat = tk.Label(
            frame_stats, text="", font=("Consolas", 11, "bold"),
            fg="#a6e3a1", bg="#313244", anchor="w"
        )
        self.lbl_hero_stat.pack(fill="x")

        self.lbl_monster_stat = tk.Label(
            frame_stats, text="", font=("Consolas", 11, "bold"),
            fg="#fab387", bg="#313244", anchor="w"
        )
        self.lbl_monster_stat.pack(fill="x", pady=(5, 0))

        # Log Pertarungan
        self.txt_log = tk.Text(
            self.root, height=6, width=65, font=("Consolas", 10),
            bg="#181825", fg="#cdd6f4", state="disabled", padx=10, pady=8
        )
        self.txt_log.pack(pady=10)

        # Tombol Aksi
        frame_btn = tk.Frame(self.root, bg="#1e1e2e")
        frame_btn.pack(pady=10)

        self.btn_serang = tk.Button(
            frame_btn, text="[1] SERANG", font=("Consolas", 12, "bold"),
            bg="#f38ba8", fg="#11111b", width=18, pady=8, cursor="hand2",
            command=self.aksi_serang
        )
        self.btn_serang.grid(row=0, column=0, padx=10)

        self.btn_heal = tk.Button(
            frame_btn, text="[2] MINUM POTION", font=("Consolas", 12, "bold"),
            bg="#94e2d5", fg="#11111b", width=18, pady=8, cursor="hand2",
            command=self.aksi_heal
        )
        self.btn_heal.grid(row=0, column=1, padx=10)

        self.update_tampilan_battle()
        monster = self.engine.get_monster_aktif()
        self.tambah_log(f"[!] Seekor {monster['nama']} menghadang jalanmu!")

    def tambah_log(self, pesan):
        self.txt_log.config(state="normal")
        self.txt_log.insert("end", pesan + "\n")
        self.txt_log.see("end")
        self.txt_log.config(state="disabled")

    def update_tampilan_battle(self):
        monster = self.engine.get_monster_aktif()
        hero = self.engine.hero

        if monster:
            self.lbl_stage.config(text=f"STAGE {self.engine.index_monster + 1}: MELAWAN {monster['nama'].upper()}")
            self.lbl_ascii.config(text=ASCII_MONSTERS[monster["nama"]], fg="#89b4fa")
            self.lbl_hero_stat.config(text=f"[HERO] {hero['nama']} | HP: {hero['hp']}/{hero['max_hp']} | Potion: {hero['potions']}")
            self.lbl_monster_stat.config(text=f"[FOE]  {monster['nama']} | HP: {monster['hp']}/{monster['max_hp']}")

    def set_tombol_aktif(self, aktif):
        state = "normal" if aktif else "disabled"
        self.btn_serang.config(state=state)
        self.btn_heal.config(state=state)

    # --- ANIMASI ASCII DI TKINTER ---
    def jalankan_animasi(self, frames, warna, callback_selesai, idx=0):
        if idx < len(frames):
            self.lbl_ascii.config(text=frames[idx], fg=warna)
            self.root.after(350, lambda: self.jalankan_animasi(frames, warna, callback_selesai, idx + 1))
        else:
            self.update_tampilan_battle()
            callback_selesai()

    def aksi_serang(self):
        self.set_tombol_aktif(False)
        monster = self.engine.get_monster_aktif()
        dmg = self.engine.hero_serang()

        frames = [
            f"\n\n   (o_o) /|                  (x_x)\n\n   {self.engine.hero['nama']} bersiap menyerang...",
            f"\n\n   (o_o)        ===> /|      (x_x)\n\n   Menebas {monster['nama']}!",
            f"\n\n   (o_o)              *SLASH!*\n\n   {monster['nama']} terkena {dmg} DAMAGE!"
        ]

        def setelah_hero_serang():
            self.tambah_log(f"> Kamu menyerang {monster['nama']} sebesar {dmg} damage!")
            self.cek_kondisi_pertarungan()

        self.jalankan_animasi(frames, "#f9e2af", setelah_hero_serang)

    def aksi_heal(self):
        if self.engine.hero["potions"] <= 0:
            messagebox.showwarning("Potion Habis", "Kamu tidak memiliki potion tersisa!")
            return

        self.set_tombol_aktif(False)
        heal = self.engine.hero_heal()

        frames = [
            "\n\n   (o_o) [POTION]\n\n   Membuka botol potion...",
            f"\n\n   * (^_^) *\n\n   HP Pulih +{heal}!"
        ]

        def setelah_heal():
            self.tambah_log(f"+ Kamu meminum potion dan memulihkan {heal} HP!")
            self.giliran_monster()

        self.jalankan_animasi(frames, "#a6e3a1", setelah_heal)

    def cek_kondisi_pertarungan(self):
        monster = self.engine.get_monster_aktif()
        if monster["hp"] <= 0:
            nama_kalah = monster["nama"]
            loot = self.engine.proses_monster_kalah()
            self.tambah_log(f"[WIN] {nama_kalah} dikalahkan! Loot: {', '.join(loot)}")

            if self.engine.get_monster_aktif() is None:
                self.root.after(1200, lambda: self.tampilkan_layar_akhir(menang=True))
            else:
                self.root.after(1200, self.lanjut_monster_berikutnya)
        else:
            self.giliran_monster()

    def lanjut_monster_berikutnya(self):
        self.update_tampilan_battle()
        monster_baru = self.engine.get_monster_aktif()
        self.tambah_log(f"\n[!] Stage berikutnya! {monster_baru['nama']} muncul!")
        self.set_tombol_aktif(True)

    def giliran_monster(self):
        monster = self.engine.get_monster_aktif()
        dmg = self.engine.monster_serang()

        frames = [
            f"\n\n   (>_<)              [!] (MONSTER)\n\n   {monster['nama']} mengamuk!",
            f"\n\n   *DUAR!*            (MONSTER)\n\n   Kamu terkena {dmg} DAMAGE!"
        ]

        def setelah_monster_serang():
            self.tambah_log(f"< {monster['nama']} membalas serangan sebesar {dmg} damage!")
            if self.engine.hero["hp"] <= 0:
                self.root.after(1000, lambda: self.tampilkan_layar_akhir(menang=False))
            else:
                self.set_tombol_aktif(True)

        self.jalankan_animasi(frames, "#f38ba8", setelah_monster_serang)

    # ==========================================
    # LAYAR 3: RINGKASAN LOOT (LIST & SET) & LEADERBOARD
    # ==========================================
    def tampilkan_layar_akhir(self, menang):
        self.bersihkan_layar()
        hasil = self.engine.get_ringkasan_akhir()

        judul = "=== VICTORY! DUNGEON DITAKLUKKAN ===" if menang else "=== GAME OVER! KAMU GUGUR ==="
        warna_judul = "#a6e3a1" if menang else "#f38ba8"

        tk.Label(
            self.root, text=judul, font=("Consolas", 16, "bold"),
            fg=warna_judul, bg="#1e1e2e"
        ).pack(pady=(25, 10))

        # Kotak Ringkasan Struktur Data (List & Set)
        frame_loot = tk.Frame(self.root, bg="#313244", padx=15, pady=12)
        frame_loot.pack(fill="x", padx=30, pady=10)

        tk.Label(
            frame_loot, text=f"Total Skor Akhir: {hasil['skor']} pts",
            font=("Consolas", 12, "bold"), fg="#f9e2af", bg="#313244", anchor="w"
        ).pack(fill="x")

        tk.Label(
            frame_loot, text=f"Semua Loot (List): {hasil['list_loot']}",
            font=("Consolas", 10), fg="#cdd6f4", bg="#313244", anchor="w", wraplength=520, justify="left"
        ).pack(fill="x", pady=(5, 0))

        teks_set = ", ".join(hasil["set_loot"]) if hasil["set_loot"] else "Tidak ada item"
        tk.Label(
            frame_loot, text=f"Loot Unik (Set): {teks_set}",
            font=("Consolas", 10), fg="#cdd6f4", bg="#313244", anchor="w", wraplength=520, justify="left"
        ).pack(fill="x", pady=(5, 0))