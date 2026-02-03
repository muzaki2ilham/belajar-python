from time import sleep
import pyfiglet
import exit, menu

def masuk():
    salam= pyfiglet.figlet_format("project PY")
    print(salam)
    bintang= "*"
    nama= input("\nMasukan namamu: ")
    while True:
        
        
        if nama == "":
            nama= input("Masukan nama yang benar: ")
        
        else:
            sleep(1)
            print("...")
            sleep(1)
            print("Berhasil Masuk\n")
            bintang_baru= bintang * (26 + len(nama))
            print(f'''
    {bintang_baru}
    *    Selamat Datang {nama}!    *
    {bintang_baru}
            ''')
            break
    menu.menu()
if __name__ == "__main__":
    masuk()