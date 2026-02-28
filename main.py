import time
from checker import cek_status
from notifier import kirim_pesan

def baca_status_lama():
    try:
        with open("status.txt", "r") as f:
            return f.read()
    except:
        return ""

def simpan_status(status):
    with open("status.txt", "w") as f:
        f.write(status)


def main():
    print("Bot monitoring dimulai...")
    kirim_pesan("Bot berhasil dijalankan 🚀")

    while True:
        status_baru = cek_status()
        status_lama = baca_status_lama()

        print("Cek status:", status_baru)

        if status_baru != status_lama:
            kirim_pesan(f"Status berubah: {status_baru}")
            simpan_status(status_baru)

        time.sleep(300)  # cek tiap 10 menit

if __name__ == "__main__":
    main()


