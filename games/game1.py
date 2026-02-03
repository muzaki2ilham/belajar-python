import random
from time import sleep

def start():
    point= 1000

    while True:
        char= "|_|"
        char_kosong= [char] * 5

        bro=random.randint(1,5)

        char_baru= char_kosong.copy()
        char_baru[ bro - 1 ] = "|0_-|"

        char_kosong= ' '.join(char_kosong)
        char_baru= ' '.join(char_baru)

        print(f"\nPoint anda = {point}")
        print(f"Perhatikan dimensi yang terbuka dibawah ini...\n{char_kosong}")
        game_menu=int(input("Dimana kira kira BRO berada? "))
        
        if game_menu > 5:
            game_menu= int(input("Perhatikan dimensinya pilih nomor yang tersedia: "))
        if game_menu== bro:
            poinbaru= point+100
            print(f"Selamat tebakan anda benar, BRO ada pada dimensi nomor {bro}\n{char_baru}")
            print("Point ditambah 100")
        else:
            poinbaru= point-100
            print(f"Tebakan anda meleset, BRO ada pada dimensi nomor {bro}\n{char_baru}")
            print("Point dikurangi 100 wkwkw...")
        
        point= poinbaru
        if point == 0:
            print("\nYahh pointmu habis tumggu...")
            sleep(3)
            print("...")
            sleep(17)
            print("Pointmu sudah 1000 lagi yeayyy...\n")
            point = 1000
        play_again= input("Apakah anda ingin lanjut main?[y/n] ")
        if play_again == "n":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break

    
        
if __name__ == '__main__':
    start()