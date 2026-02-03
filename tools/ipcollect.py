import socket
from time import sleep

def getIP():
    while True:
        hostname= input("Masukan alamat domain: ")
        ip_address= socket.gethostbyname(hostname)

        print(f'Domain {hostname}\nIp Addressnya adalah {ip_address}')

        pesan= input("Apakah anda ingin menggunakannya lagi?[y/n] ")
        if pesan == "n":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break

if __name__ == '__main__':
    getIP()