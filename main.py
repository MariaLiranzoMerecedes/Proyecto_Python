
import requests

def obtener_ip_publica():
    respuesta = requests.get("https://api64.ipify.org?format=json")
    return respuesta.json()["ip"]

if __name__ == "__main__":
    print("Tu IP pública es:", obtener_ip_publica())
