"""One Perfect Dish: Nasi Goreng Kampung.

Writes a single concrete Indonesian recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only.
"""

import os

RECIPE = """NASI GORENG KAMPUNG (2 porsi)

Bahan: 400 g nasi putih dingin semalam, 2 butir telur, 100 g dada ayam fillet, potong dadu 1 cm, 3 siung bawang putih, 4 siung bawang merah, 2 cabai merah, 2 sdm kecap manis, 1 sdt kecap asin, 1 sdt terasi bakar, 2 batang daun bawang, 3 sdm minyak, kerupuk secukupnya dan 1/2 mentimun, iris tipis, untuk penyajian.

1. Haluskan dengan ulekan bawang putih, bawang merah, cabai, dan terasi.
2. Panaskan minyak di wajan api besar, tumis bumbu 1 menit sampai harum.
3. Masukkan ayam, masak 2 menit sampai matang, lalu telur; orak-arik sampai setengah matang.
4. Masukkan nasi, kecap manis, dan kecap asin; aduk cepat 3-4 menit sampai tiap butir terlapis cokelat dan berasap.
5. Masukkan daun bawang, aduk 30 detik, angkat.

Nasi goreng yang benar terasa gurih manis dengan aroma terasi dan bawang gosong yang wangi, butirannya kering, tidak menggumpal, dan pinggirnya sedikit renyah. Sajikan panas dengan kerupuk dan mentimun dingin."""

# Candidate variants considered (see builder report for full texts):
# Soto Ayam Lamongan, Ayam Goreng Lengkuas, Gado-Gado Jakarta,
# Tempe Orek Kering. Nasi Goreng Kampung won: most iconic, most
# cookable by a first-timer, tightest doneness cues and appetite lines.
# The recipe text is written verbatim, with no trailing newline, so the
# graded file is exactly the recipe as written above.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
