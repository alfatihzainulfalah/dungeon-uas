# data_game.py

ASCII_MONSTERS = {
    "Goblin": r"""
       ,      ,
      /(.-""-.)\

  |\  \/      \/  /|
  | \ / =.  .= \ / |
  \( \   o\/o   / )/
   \_, '-/  \-' ,_/
     /   \__/   \
     \ \__/\__/ /
    """,
    "Skeleton": r"""
        .-"-.
       /     \

      | () () |
       \  ^  /
        |||||
       /|||||\
      / ||||| \
    """,
    "Dungeon Boss": r"""
      /^\     /^\
     /   \   /   \
    (  (o)   (o)  )
     \   .---.   /
      \  '---'  /
     /|`-------'|\
    / |  |||||  | \
    """
}

def get_daftar_monster():
    """Mengembalikan salinan daftar monster baru setiap kali game dimulai."""
    return [
        {"nama": "Goblin", "hp": 45, "max_hp": 45, "attack": 10, "skor": 100, "loot": ["Belati Karat", "Koin Emas"]},
        {"nama": "Skeleton", "hp": 65, "max_hp": 65, "attack": 15, "skor": 250, "loot": ["Perisai Tulang", "Koin Emas"]},
        {"nama": "Dungeon Boss", "hp": 95, "max_hp": 95, "attack": 20, "skor": 500, "loot": ["Sisik Naga", "Pedang Legendaris"]}
    ]

def get_leaderboard_awal():
    """Mengembalikan data pemain awal untuk papan peringkat."""
    return [
        {"nama": "Arthur", "skor": 450},
        {"nama": "Luna", "skor": 750},
        {"nama": "Kael", "skor": 300}
    ]
