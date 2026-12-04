"""Kaset dari Stasiun — entry make.fun "Cerita Pendek Terbaik untuk Animasi AI".

Program ini menulis satu cerita pendek ke /output/entry.txt.
Cerita ditulis dalam bahasa Indonesia, 796 karakter, dan tidak diubah
apa pun dari teks pemenang turnamen juri buta.
"""

from pathlib import Path

# Cerita yang ditulis: penjual kaset di emperan stasiun, satu kaset
# tanpa label, dan kejutan yang baru terasa di kalimat terakhir.
STORY = '''Di emperan Stasiun Gambir, Bang Romi menjual kaset bekas. Setiap kaset ia putar sebentar untuk memastikan pitanya tidak putus. Suatu sore seorang pemuda membeli kaset tanpa label seharga lima ribu, hanya karena sampulnya gambar laut. Di rumah, pemuda itu memutarnya di tape deck warisan ayahnya. Bukan lagu yang keluar, melainkan suara seorang lelaki sedang membacakan dongeng tentang perahu dan badai. Suara itu berhenti di tengah kalimat, lalu terdengar bunyi klik. Pemuda itu memutar ulang kaset itu tiga kali. Keesokan harinya ia kembali ke stasiun dan membeli semua kaset tanpa label yang Romi punya. "Ayah saya dulu sopir bus antarkota," katanya. "Dia suka merekam dongeng untuk saya." Romi mengangguk dan mengeluarkan satu kaset dari sakunya. "Yang ini jangan dibeli. Yang ini punya saya."'''

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_entry() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
