import socket
import sys
import ipaddress
import whois
import requests
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup



red = "\033[31m"
verde = "\033[32m"
restart = "\033[0m"



def resolve_alvo(alvo):
    try:
        ip_obj = ipaddress.ip_address(alvo)
        return [ip_obj]
    except ValueError:
        pass


    try:
        infos = socket.getaddrinfo(alvo, None)
        ips = set()
        for info in infos:
            familia, _, _, _, sockaddr = info
            ip_str = sockaddr[0]
            try:
                ip_obj = ipaddress.ip_address(ip_str)
                ips.add(ip_obj)
            except ValueError:
                continue
        return list(ips) if ips else None
    except socket.gaierror:
        return None

def scan_port(ip_obj, porta):
    try:
        if ip_obj.version == 4:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        else:
            s = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
        s.settimeout(1)
        resposta = s.connect_ex((str(ip_obj), porta))
        if resposta == 0:
            print(f"{verde}[*] {ip_obj}:{porta} ABERTA!{restart}")
        s.close()
    except Exception:
        pass

def scan_ports():
    alvo = input(f"{red}Digite o IP/Dominio alvo: {restart}")
    ip_objs = resolve_alvo(alvo)
    if not ip_objs:
        print(f"{red}Alvo inválido!{restart} {verde}Digite um IP ou hostname válido.{restart}")
        return

    print(f"{red}Iniciando scan nos IPs: {', '.join(str(ip) for ip in ip_objs)}{restart}")
    with ThreadPoolExecutor(max_workers=100) as executor:
        for ip_obj in ip_objs:
            for porta in range(1, 1025):
                executor.submit(scan_port, ip_obj, porta)

def consulta_whois():
    data_criacao = None
    alvo = input(f"{red}Digite o Dominio que deseja consultar: {restart}")
    consulta = whois.whois(alvo)
    print(f"{verde}Informações obtidas pela consulta whois{restart}")
    print(f"{verde}Organizaçao:{restart} {consulta['org']}")
    print(f"{verde}Criador: {restart}{consulta['registrar']}")
    print(f"{verde}emails: {restart}{consulta['emails']}")
    if isinstance(consulta['creation_date'], list):
        if len(consulta['creation_date']) > 1:
            data_criacao = consulta['creation_date'][1]
        else:
            data_criacao = consulta["creation_date"][0]
    else:
        data_criacao = consulta["creation_date"]
    print(f"{verde}criado em: {data_criacao}{restart}")
    print(f"{verde}Servidores: {restart}{consulta['name_servers']}")
    print(f"{verde}Cidade: {restart}{consulta['city']}")
    print(f"{verde}Estado: {restart}{consulta['state']}")
    print(f"{verde}Pais: {restart}{consulta['country']}")
    print(f"Caso algumas das informações esteja como {verde}(REDACTED FOR PRIVACY/none){restart}, é por que a empresa restringiu essas informções da internet")


def detectar_tecnologias():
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


opcoes = {
    1:scan_ports,
    2:consulta_whois,
    3:detectar_tecnologias,
    4:sys.exit
}


