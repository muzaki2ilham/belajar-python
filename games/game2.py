import random
from time import sleep

def start():
    while True:
        angka= random.randint(1,99)
        angka2= random.randint(1,99)
        angka3= random.randint(1,99)
        angka4= random.randint(1,99)

        angka_baru= [angka, angka2, angka3, angka4]
        gacha= angka_baru.copy()

        pilih= int(input(f"\n{gacha}\nSilahkan pilih angka yang akan keluar: "))
        tebakan= random.choice(gacha)
        if pilih not in gacha:
            pilih= int(input("Pilih angka yang tersedia: "))
        if pilih== tebakan:
            print("Selamat Kamu dapat 1M")
        else:
            print(f"yah, angka yang benar {tebakan}")

        play_again= input("Apakah anda ingin lanjut main?[y/n] ")
        if play_again == "n":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break

    

if __name__ == '__main__':
    start()