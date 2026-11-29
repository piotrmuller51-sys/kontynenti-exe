import urllib.request, csv

url = "https://ourworldindata.org/grapher/population-by-broad-age-group.csv?v=1&csvType=full&useColumnShortNames=true"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

print("Pobieranie danych ONZ dla kontynentow...")
try:
    with urllib.request.urlopen(req) as resp:
        lines = [line.decode("utf-8") for line in resp.readlines() if line.strip()]

    reader = csv.reader(lines)
    headers = next(reader)
    idx_15 = next(i for i, h in enumerate(headers) if "15_24" in h or "15" in h)

    kontynenty = {
        "Asia": "Azja",
        "Africa": "Afryka",
        "Europe": "Europa",
        "North America": "Ameryka Polnocna",
        "South America": "Ameryka Poludniowa",
        "Oceania": "Oceania"
    }

    wyniki = []
    for row in reader:
        if len(row) < 4:
            continue
        entity, code, year, *ages = row
        if entity in kontynenty and int(year) >= 2020:
            liczba = dict(enumerate(row)).get(idx_15)
            wyniki.append([kontynenty[entity], int(year), int(float(liczba) / 10)])

    wyniki.sort(key=lambda x: (-x[1], -x[2]))

    with open("kontynenty_18_lat.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Kontynent", "Rok", "Szacowana_liczba_18_latkow"])
        w.writerows(wyniki)

    print("\nGotowe! Zapisano w kontynenty_18_lat.csv\n")
    for r in wyniki:
        print(f"{r[0]:19} | {r[1]} | {r[2]: ,}")
except Exception as e:
    print("Blad:", e)

input("\nNacisnij Enter, aby zamknac...")
