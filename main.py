#!/usr/bin/env python3
"""Cerita pendek Bahasa Indonesia untuk animasi AI.

Menulis satu cerita pendek orisinal (maksimal 1000 karakter)
ke entry.txt di direktori output make.fun.
"""
import os

STORY = (
    "Ratna memotret turis di Pantai Parangtritis dengan kamera Polaroid tua "
    "peninggalan kakeknya. Sekali jepret, sekali bayar, foto langsung jadi.\n\n"
    "Suatu sore, sepasang suami istri muda meminta difoto di depan ombak. "
    "Ratna menekan tombol. Kamera berdesis, foto keluar putih. Ia "
    "mengibas-ngibaskannya seperti biasa.\n\n"
    "Gambar muncul perlahan: bukan pasangan itu. Seorang lelaki berkemeja "
    "kotak-kotak merangkul perempuan bergelang perak, berdiri di pantai yang "
    "sama, dengan ombak yang sama.\n\n"
    "Tangan Ratna gemetar. Gelang itu sama persis dengan gelang di "
    "pergelangan tangannya — gelang warisan neneknya, yang tidak pernah ia "
    "lepas.\n\n"
    "Pasangan muda itu tertawa, mengambil foto, dan pergi. Di belakang foto, "
    "tinta biru yang sudah pudar menulis: \"Untuk yang memotret kami hari "
    "ini.\"\n\n"
    "Ratna mengangkat kamera dan memotret pantai yang kosong. Foto keluar "
    "putih, lalu gambar muncul: lelaki berkemeja kotak-kotak itu melambaikan "
    "tangan ke arahnya."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
