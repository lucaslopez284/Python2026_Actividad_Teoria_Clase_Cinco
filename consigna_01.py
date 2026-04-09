import csv
import json
ruta = "songs_normalize.csv"
lista = []

with open(ruta, "r", encoding="utf-8") as archivo:
    csv_reader = csv.DictReader(archivo)
    for fila in csv_reader:
        lista.append(fila)
info_imprimir = json.dumps(lista, indent=4)

lista_cumplen = list(filter(lambda cancion: len(cancion["genre"].split(",")) > 2, lista))
with open("CancionesConGeneros.json", "w", encoding="utf-8") as archivo_json:
    json.dump(lista_cumplen, archivo_json, indent=4)
