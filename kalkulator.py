#!/usr/bin/env python3
"""
Aplikasi Kalkulator Sederhana
Dibuat untuk melakukan operasi matematika dasar.
"""


def tambah(a: float, b: float) -> float:
    """Fungsi untuk menambahkan dua bilangan."""
    return a + b


def kurang(a: float, b: float) -> float:
    """Fungsi untuk mengurangkan dua bilangan."""
    return a - b


def kali(a: float, b: float) -> float:
    """Fungsi untuk mengalikan dua bilangan."""
    return a * b


def bagi(a: float, b: float) -> float:
    """Fungsi untuk membagi dua bilangan."""
    if b == 0:
        raise ValueError("Tidak dapat membagi dengan nol!")
    return a / b


def pangkat(a: float, b: float) -> float:
    """Fungsi untuk menghitung pangkat."""
    return a ** b


def akar_kuadrat(a: float) -> float:
    """Fungsi untuk menghitung akar kuadrat."""
    if a < 0:
        raise ValueError("Tidak dapat menghitung akar kuadrat dari bilangan negatif!")
    return a ** 0.5


def tampilkan_menu():
    """Menampilkan menu operasi kalkulator."""
    print("\n=== Kalkulator Sederhana ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Akar Kuadrat")
    print("7. Keluar")


def dapatkan_input_bilangan(prompt: str) -> float:
    """Mendapatkan input bilangan dari pengguna."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Input tidak valid. Silakan masukkan angka.")


def main():
    """Fungsi utama untuk menjalankan kalkulator."""
    print("Selamat datang di Kalkulator Sederhana!")
    
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (1-7): ")

        if pilihan == "7":
            print("Terima kasih! Program berakhir.")
            break

        if pilihan not in ("1", "2", "3", "4", "5", "6"):
            print("Pilihan tidak valid. Silakan pilih 1-7.")
            continue

        try:
            if pilihan == "6":
                # Operasi akar kuadrat hanya memerlukan satu input
                a = dapatkan_input_bilangan("Masukkan bilangan: ")
                hasil = akar_kuadrat(a)
                print(f"Hasil akar kuadrat dari {a} adalah: {hasil}")
            else:
                # Operasi lainnya memerlukan dua input
                a = dapatkan_input_bilangan("Masukkan bilangan pertama: ")
                b = dapatkan_input_bilangan("Masukkan bilangan kedua: ")

                if pilihan == "1":
                    hasil = tambah(a, b)
                    print(f"Hasil {a} + {b} = {hasil}")
                elif pilihan == "2":
                    hasil = kurang(a, b)
                    print(f"Hasil {a} - {b} = {hasil}")
                elif pilihan == "3":
                    hasil = kali(a, b)
                    print(f"Hasil {a} * {b} = {hasil}")
                elif pilihan == "4":
                    hasil = bagi(a, b)
                    print(f"Hasil {a} / {b} = {hasil}")
                elif pilihan == "5":
                    hasil = pangkat(a, b)
                    print(f"Hasil {a} ^ {b} = {hasil}")
        except ValueError as e:
            print(f"Kesalahan: {e}")
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")


if __name__ == "__main__":
    main()
