import json
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


LOKASI_DATA = Path(__file__).with_name("tugas.json")
MENU = """
=== Daftar Tugas ===
1. Tambah tugas
2. Tampilkan daftar tugas
3. Tandai tugas selesai
4. Hapus tugas
0. Keluar
"""


def muat_tugas(lokasi):
    try:
        with lokasi.open(encoding="utf-8") as berkas:
            daftar_tugas = json.load(berkas)
    except FileNotFoundError:
        return []

    if not isinstance(daftar_tugas, list):
        raise ValueError("isi tugas.json harus berupa daftar tugas")

    for tugas in daftar_tugas:
        if (
            not isinstance(tugas, dict)
            or not isinstance(tugas.get("judul"), str)
            or not isinstance(tugas.get("selesai"), bool)
        ):
            raise ValueError("setiap tugas harus memiliki judul dan status selesai")

    return daftar_tugas


def simpan_tugas(lokasi, daftar_tugas):
    lokasi_sementara = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=lokasi.parent, delete=False
        ) as berkas:
            lokasi_sementara = Path(berkas.name)
            json.dump(daftar_tugas, berkas, ensure_ascii=False, indent=2)
            berkas.write("\n")
        lokasi_sementara.replace(lokasi)
    finally:
        if lokasi_sementara is not None:
            lokasi_sementara.unlink(missing_ok=True)


def tampilkan_tugas(daftar_tugas):
    if not daftar_tugas:
        print("Daftar tugas masih kosong.")
        return

    for nomor, tugas in enumerate(daftar_tugas, start=1):
        status = "Selesai" if tugas["selesai"] else "Belum selesai"
        print(f"{nomor}. [{status}] {tugas['judul']}")


def pilih_tugas(daftar_tugas):
    tampilkan_tugas(daftar_tugas)
    if not daftar_tugas:
        return None

    pilihan = input("Masukkan nomor tugas (0 untuk batal): ").strip()
    try:
        nomor = int(pilihan)
    except ValueError:
        print("Masukkan nomor tugas yang tersedia.")
        return None

    if nomor == 0:
        return None
    if not 1 <= nomor <= len(daftar_tugas):
        print("Nomor tugas tidak tersedia.")
        return None

    return nomor - 1


def tambah_tugas(daftar_tugas):
    judul = input("Judul tugas: ").strip()
    if not judul:
        print("Judul tugas wajib diisi.")
        return None

    return [*daftar_tugas, {"judul": judul, "selesai": False}]


def tandai_selesai(daftar_tugas):
    indeks = pilih_tugas(daftar_tugas)
    if indeks is None:
        return None

    tugas = daftar_tugas[indeks]
    if tugas["selesai"]:
        print("Tugas ini sudah selesai.")
        return None

    daftar_baru = daftar_tugas.copy()
    daftar_baru[indeks] = {**tugas, "selesai": True}
    return daftar_baru


def hapus_tugas(daftar_tugas):
    indeks = pilih_tugas(daftar_tugas)
    if indeks is None:
        return None

    daftar_baru = daftar_tugas.copy()
    daftar_baru.pop(indeks)
    return daftar_baru


def main():
    try:
        daftar_tugas = muat_tugas(LOKASI_DATA)
    except (OSError, ValueError) as kesalahan:
        print(f"Gagal membaca tugas.json: {kesalahan}", file=sys.stderr)
        return 1

    tindakan = {"1": tambah_tugas, "3": tandai_selesai, "4": hapus_tugas}

    while True:
        print(MENU)
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            return 0
        if pilihan == "2":
            tampilkan_tugas(daftar_tugas)
            continue
        if pilihan not in tindakan:
            print("Pilih 0 sampai 4.")
            continue

        daftar_baru = tindakan[pilihan](daftar_tugas)
        if daftar_baru is None:
            continue

        try:
            simpan_tugas(LOKASI_DATA, daftar_baru)
        except OSError as kesalahan:
            print(f"Gagal menyimpan tugas: {kesalahan}", file=sys.stderr)
        else:
            daftar_tugas = daftar_baru
            print("Perubahan disimpan.")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except EOFError:
        print()
        sys.exit(0)
    except KeyboardInterrupt:
        print()
        sys.exit(130)
