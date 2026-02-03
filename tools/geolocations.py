import requests
import json
import pprint
from time import sleep

def start():
    while True:
        ip= input("Masukan Ip Address: ")
        url= 'https://geolocation-db.com/jsonp/'+ ip
        response= requests.get(url)
        geolocation= response.content.decode()
        geolocation= geolocation.split("(")[1].strip(")")
        geolocation= json.loads(geolocation)
        for k,v in geolocation.items():
            pprint.pprint (str (k) + ':' + str(v))
        
        pesan= input("Apakah anda ingin menggunakannya lagi?[y/n] ")
        if pesan == "n":
            sleep(1)
            print("Kembali ke menu...")
            sleep(1)
            break

if __name__ == '__main__':
    start()
