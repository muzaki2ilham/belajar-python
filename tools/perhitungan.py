from time import sleep

def word(teks):
    jumlah_kata= len(teks.split())
    jumlah_char= len(teks)
    jumlah_char_no_spasi= len(teks.replace(" ",""))

    return jumlah_kata, jumlah_char, jumlah_char_no_spasi

def main():
    while True:
        teks= input("Masukan kalimat: \n")

        jumlah_kata, jumlah_char, jumlah_char_no_spasi= word(teks)

        print("Jumlah kata: ",jumlah_kata)
        print("Jumlah karakter (termasuk spasi): ",jumlah_char)
        print("Jumlah karakter (tanpa spasi): ",jumlah_char_no_spasi)

        pilih= input("Apakah sudah selesai?[y/n] ")
        if pilih == "y":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break
    

if __name__ == '__main__':
    main()
