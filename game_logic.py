# game_logic.py
import random
from data_game import get_daftar_monster, get_leaderboard_awal

class GameEngine:
    def __init__(self, nama_hero):
        # Struktur Data Dictionary untuk Hero
        self.hero = {
            "nama": nama_hero if nama_hero.strip() else "Petualang",
            "hp": 100,
            "max_hp": 100,
            "attack": 22,
            "potions": 3
        }
        self.monsters = get_daftar_monster()
        self.index_monster = 0
        self.inventaris_mentah = []  # List (menyimpan semua loot termasuk duplikat)
        self.total_skor = 0

    def get_monster_aktif(self):
        if self.index_monster < len(self.monsters):
            return self.monsters[self.index_monster]
        return None

    def hero_serang(self):
        monster = self.get_monster_aktif()
        damage = random.randint(self.hero["attack"] - 5, self.hero["attack"] + 6)
        monster["hp"] = max(0, monster["hp"] - damage)
        return damage

    def hero_heal(self):
        if self.hero["potions"] > 0:
            heal = 30
            self.hero["hp"] = min(self.hero["max_hp"], self.hero["hp"] + heal)
            self.hero["potions"] -= 1
            return heal
        return 0

    def monster_serang(self):
        monster = self.get_monster_aktif()
        damage = random.randint(monster["attack"] - 3, monster["attack"] + 4)
        self.hero["hp"] = max(0, self.hero["hp"] - damage)
        return damage

    def proses_monster_kalah(self):
        monster = self.get_monster_aktif()
        self.total_skor += monster["skor"]
        self.inventaris_mentah.extend(monster["loot"])
        loot_didapat = monster["loot"]
        self.index_monster += 1
        return loot_didapat

    def get_ringkasan_akhir(self):
        # Menggunakan SET untuk menghapus item duplikat
        inventaris_unik = set(self.inventaris_mentah)

        # Menggabungkan skor pemain ke leaderboard
        leaderboard = get_leaderboard_awal()
        leaderboard.append({"nama": self.hero["nama"], "skor": self.total_skor})

        # SORTING (Bubble Sort Descending berdasarkan skor)
        n = len(leaderboard)
        for i in range(n):
            for j in range(0, n - i - 1):
                if leaderboard[j]["skor"] < leaderboard[j + 1]["skor"]:
                    leaderboard[j], leaderboard[j + 1] = leaderboard[j + 1], leaderboard[j]

        return {
            "list_loot": self.inventaris_mentah,
            "set_loot": inventaris_unik,
            "skor": self.total_skor,
            "leaderboard": leaderboard
        }
