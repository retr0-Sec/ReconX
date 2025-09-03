from funcoes import *
red = "\033[31m"
verde = "\033[32m"
restart = "\033[0m"



print(f" {red}WebReconTool v1.0 - by retr0   {restart}")
print(f"{red}Bem vindo ao {restart}{verde}ReconX{restart}{red},Ferramenta de recon completa!{restart}")
while True:
    print(f"{red}Qual será sua escolha: {restart}")
    print(f"{red}[1] Scanner de IPs/Sites\n[2] Consulta Whois\n[3] Detector de Tecnologias\n[4] Sair{restart}")
    try:
        escolha = int(input(f"{red}Escolha o que deseja:{restart}"))
    except ValueError:
        print("Digite um numero conforme o INDICE a frente das opçoẽs")
        continue
    if escolha in opcoes:
            opcoes[escolha]()
            menu = input("Quer voltar ao menu? [Y|n] ").lower()
            if menu == "y" or menu == "yes" or menu == None:
                continue
            elif menu == "n" or menu == "no":
                break
