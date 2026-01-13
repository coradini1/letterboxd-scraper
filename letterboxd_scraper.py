import requests
import time
import json
import os
from bs4 import BeautifulSoup

# ---------------- Config ----------------
WATCHLIST_URL = "https://letterboxd.com/coradini1/watchlist/"
PROCESSED_FILE = "processed.json"  # na mesma pasta do script
BUSCAS_FILE = "buscas.txt"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
PAUSE_PER_FILM = 1  # segundos
# ---------------------------------------

# Carrega filmes já processados
if os.path.exists(PROCESSED_FILE):
    with open(PROCESSED_FILE, "r") as f:
        processed = json.load(f)
else:
    processed = {}

headers = {"User-Agent": USER_AGENT}
os.makedirs(os.path.dirname(BUSCAS_FILE) or ".", exist_ok=True)

def save_processed():
    with open(PROCESSED_FILE, "w") as f:
        json.dump(processed, f, indent=2)

def get_watchlist_page(page):
    url = f"{WATCHLIST_URL}page/{page}/" if page > 1 else WATCHLIST_URL
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
    return r.text

def parse_films(html):
    soup = BeautifulSoup(html, "html.parser")
    films = []
    for poster in soup.select("div.film-poster"):
        try:
            parent = poster.parent
            title = poster.find("img")["alt"]
            endpoint = parent.get("data-details-endpoint")
            # Converte /film/slug/json/ para /film/slug/
            link = endpoint.replace("/json/", "/") if endpoint else None
            if link and title:
                films.append({"title": title, "link": link})
        except (TypeError, KeyError, AttributeError) as e:
            print(f"[WARNING] Erro ao parsear filme: {e}")
            continue
    return films

def get_film_year(film_link):
    url = f"https://letterboxd.com{film_link}"
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    title_tag = soup.find("title")
    if title_tag:
        import re
        m = re.search(r"\((\d{4})\)", title_tag.text)
        if m:
            return m.group(1)
    return None

def write_to_buscas(title, year):
    termo = f"{title} {year}"
    with open(BUSCAS_FILE, "a") as f:
        f.write(termo + "\n")
    print(f"[SUCCESS] Gravado em buscas.txt: {termo}")

def main():
    page = 1
    while True:
        try:
            url_to_fetch = f"{WATCHLIST_URL}page/{page}/" if page > 1 else WATCHLIST_URL
            print(f"[INFO] Buscando pagina: {url_to_fetch}")
            html = get_watchlist_page(page)
            print(f"[OK] Pagina carregada, tamanho: {len(html)} bytes")
            films = parse_films(html)
            print(f"[OK] {len(films)} filmes encontrados")
            if not films:
                print("[OK] Nenhum filme encontrado, encerrando")
                break

            for film in films:
                key = film["title"]
                if key in processed:
                    continue

                print(f"[PROCESSING] Buscando ano de: {film['title']}")
                try:
                    year = get_film_year(film["link"])
                    if year:
                        write_to_buscas(film["title"], year)
                        processed[key] = year
                        save_processed()
                        time.sleep(PAUSE_PER_FILM)
                    else:
                        print(f"[WARNING] Ano nao encontrado: {film['title']}")
                except Exception as e:
                    print(f"[ERROR] Erro ao processar {film['title']}: {e}")

            page += 1
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                print("[ERROR] Bloqueado pelo Letterboxd (429). Aguardando 30 min...")
                time.sleep(1800)
            else:
                print(f"[ERROR] HTTP error: {e}")
                break
        except Exception as e:
            print(f"[ERROR] Erro: {e}")
            break

if __name__ == "__main__":
    main()
