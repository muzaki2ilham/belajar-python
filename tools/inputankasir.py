from tools import kasir
from time import sleep

def add():
    kode_barang = input('Kode barang: ')
    nama_barang= input('Nama barang: ')
    harga_barang= int(input('Harga barang: '))
    stok_barang= int(input('Stok barang: '))

    kasir.masukan_barang(kode_barang, nama_barang, harga_barang, stok_barang)

def cek():
    pass

def start():
    while True:
        pilih= int(input('Menu:\n1. Tambah barang\n2. Cek barang\n3. Kembali\n\nPilih menu: '))
        if pilih == 1:
            add()
        elif pilih == 2:
            cek()
        else:
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break
    

if __name__ == '__main__':
    start()
        