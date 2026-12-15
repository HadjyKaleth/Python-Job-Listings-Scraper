import csv

import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
ARCHIVO_CSV = "trabajos.csv"
CAMPOS = ["titulo", "empresa", "ubicacion", "url"]


def descargar_pagina(url):
    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        print(f"Error al descargar la página: {error}")
        return None
    return respuesta.text


def obtener_texto(tarjeta, etiqueta, clase):
    elemento = tarjeta.find(etiqueta, class_=clase)
    if elemento is None:
        return ""
    return elemento.text.strip()


def obtener_url_apply(tarjeta):
    for enlace in tarjeta.find_all("a"):
        if enlace.text.strip().lower() == "apply":
            return enlace.get("href", "")
    return ""


def extraer_trabajos(html):
    soup = BeautifulSoup(html, "html.parser")
    tarjetas = soup.find_all("div", class_="card")

    trabajos = []
    for tarjeta in tarjetas:
        trabajos.append({
            "titulo": obtener_texto(tarjeta, "h2", "title"),
            "empresa": obtener_texto(tarjeta, "h3", "company"),
            "ubicacion": obtener_texto(tarjeta, "p", "location"),
            "url": obtener_url_apply(tarjeta),
        })
    return trabajos


def guardar_csv(trabajos, archivo):
    with open(archivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(trabajos)


def main():
    html = descargar_pagina(URL)
    if html is None:
        return

    trabajos = extraer_trabajos(html)
    guardar_csv(trabajos, ARCHIVO_CSV)
    print(f"Se guardaron {len(trabajos)} ofertas en {ARCHIVO_CSV}")


if __name__ == "__main__":
    main()