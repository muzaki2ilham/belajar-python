from games import game1, game2, game3
from tools import kalkulator, inputankasir, perhitungan, ipcollect, geolocations
import exit

def menu():
    while True:
        print(f'''
    +-----------------------------------+
    |         Silahkan Pilih Menu       |
    +-----------------------------------+
    |                                   |
    |  [1] Game: 1. Hiding BRO          |
    |            2. Judi Online         |
    |            3. Kertas, Gunting,    |
    |               Batu                |
    |                                   |
    |  [2] Tool: 1. Kalkulator          |
    |            2. Kasir Lite          |
    |            3. Word Count          |
    |            4. IPcollector         |
    |            5. Lacak IPAddress     |
    |                                   |
    |  [3] Keluar                       |  
    |                                   |
    +-----------------------------------+
        ''')
        pilihan= input("pilih menu yang tersedia (contoh game1, tool2, 3 untuk keluar): ")
        print("")
        if pilihan == "game1":
            game1.start()
        if pilihan == "game2":
            game2.start()
        if pilihan == "game3":
            game3.start()
        if pilihan == "tool1":
            kalkulator.start()
        if pilihan == "tool2":
            inputankasir.start()
        if pilihan == "tool3":
            perhitungan.main()
        if pilihan == "tool4":
            ipcollect.getIP()
        if pilihan == "tool5":
            geolocations.start()
        if pilihan == "3":
            exit.exit()
            break

if __name__ == '__main__':
    menu()
    
