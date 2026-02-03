import random
from time import sleep
def start():
    while True:
        pilihan= input("Pilih Kertas/Gunting/Batu! ")

        gunting= "✂"
        batu= "cO0o"
        kertas= "|X|"

        opsi= (gunting, batu, kertas)
        win= random.choice(opsi)

        if pilihan == "Gunting".lower() and win == "|X|":
            print(f"Selamat anda menang!!\nJawaban:\n{gunting}  vs {win}")
        elif pilihan == "Gunting".lower() and win == "cO0o":
            print(f"Anda Kalah\nJawaban:\n{gunting}  vs {win}")
        elif pilihan == "Batu".lower() and win == "✂":
            print(f"Selamat anda menang!!\nJawaban:\n{batu} vs {win}")
        elif pilihan == "Batu".lower() and win == "|X|":
            print(f"Anda Kalah\nJawaban:\n{batu} vs {win}")
        elif pilihan == "Kertas".lower() and win == "cO0o":
            print(f"Selamat anda menang!!\nJawaban:\n{kertas} vs {win}")
        elif pilihan == "Kertas".lower() and win == "✂":
            print(f"Anda Kalah\nJawaban:\n{kertas} vs {win}")
        else:
            print("Seri....")
        
        play_again= input("Apakah ingin lanjut bermain?[y/n] ")
        if play_again == "n":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break

if __name__=='__main__':
    start()