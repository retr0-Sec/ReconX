import requests
from bs4 import BeautifulSoup

red = "\033[31m"
verde = "\033[32m"
restart = "\033[0m"

def detectar_tecnologias_requests():
    url = input(f"{red}Digite o site alvo (ex: https://exemplo.com): {restart}")

    try:
        r = requests.get(url, timeout=5)
        tecnologias = set()

        # Detectar por headers
        server = r.headers.get("Server")
        if server:
            tecnologias.add(f"Servidor: {server}")
        powered = r.headers.get("X-Powered-By")
        if powered:
            tecnologias.add(f"X-Powered-By: {powered}")

        # Detectar por HTML
        soup = BeautifulSoup(r.text, "html.parser")
        metas = soup.find_all("meta")
        for meta in metas:
            if meta.get("name") and "generator" in meta.get("name").lower():
                tecnologias.add(f"Meta generator: {meta.get('content')}")

        if tecnologias:
            print(f"{verde}Tecnologias detectadas:{restart}")
            for tech in tecnologias:
                print(tech)
        else:
            print(f"{red}Nenhuma tecnologia detectada{restart}")

    except requests.exceptions.RequestException as e:
        print(f"{red}Erro ao acessar o site: {e}{restart}")



detectar_tecnologias_requests()
