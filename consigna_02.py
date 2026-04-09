import csv
import json
from collections import Counter
ruta = "songs_normalize.csv"
lista = []
with open(ruta, "r", encoding="utf-8") as archivo:
    csv_reader = csv.DictReader(archivo)
    for fila in csv_reader:
        lista.append(fila)
info_imprimir = json.dumps(lista, indent=4)
lista_2019 = list(filter(lambda cancion: int(cancion["year"]) == 2019, lista))
contador = Counter(artista["artist"] for artista in lista_2019)
top_5 = contador.most_common(5)
with open("Artistas2019.json", "w", encoding="utf-8") as archivo_json:
    json.dump(top_5, archivo_json, indent=4)