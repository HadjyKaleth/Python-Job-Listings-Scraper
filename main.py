import requests
from bs4 import BeautifulSoup
import csv 

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url)

print(f"El codigo de estado es: {response.status_code}")

soup = BeautifulSoup(response.text, "html.parser")

ofertas = soup.find_all("div", class_="card")

print(f"Hay {len(ofertas)} ofertas")