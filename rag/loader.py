import requests
from bs4 import BeautifulSoup
import pandas as pd

def load_urls(csv_file):
    df = pd.read_csv(csv_file)

    texts = []

    for url in df["url"]:
        try:
            r = requests.get(url)
            soup = BeautifulSoup(r.text, "html.parser")
            texts.append(soup.get_text())
        except Exception as e:
            print(f"Error loading URL {url}: {e}")

    return texts