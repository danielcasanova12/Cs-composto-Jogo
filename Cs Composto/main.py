import requests
import sys

def valida_palavra(palavra):
    """Verifica se a palavra começa com C ou S, ou se é composta."""
    if " " in palavra:
        return False, "A palavra não pode ser composta (conter espaços)."

    if palavra.lower().startswith('c') or palavra.lower().startswith('s'):
        return False, "A palavra não pode começar com a letra C ou S."

    return True, ""

def tem_relacao(palavra1, palavra2):
    """Verifica se há relação entre as palavras."""
    p1 = palavra1.lower()
    p2 = palavra2.lower()

    # Relação simples: uma palavra contém a outra
    if p1 in p2 or p2 in p1:
        return True

    # Relação mais complexa usando a API do Dicionário Aberto
    # Verificamos se uma palavra aparece na definição da outra
    try:
        response = requests.get(f"https://api.dicionario-aberto.net/word/{p2}", timeout=5)
        if response.status_code == 200:
            dados = response.json()
            for entrada in dados:
                xml = entrada.get('xml', '').lower()
                if p1 in xml:
                    return True
    except:
        pass

    try:
        response = requests.get(f"https://api.dicionario-aberto.net/word/{p1}", timeout=5)
        if response.status_code == 200:
            dados = response.json()
            for entrada in dados:
                xml = entrada.get('xml', '').lower()
                if p2 in xml:
                    return True
    except:
        pass

    return False

def main():
    print("=======================================")
    print("Bem-vindo ao Jogo C S Composto!")
    print("Regras:")
    print("1. Não digite palavras que comecem com C ou S.")
    print("2. Não digite palavras compostas (com espaços).")
    print("3. Cada nova palavra deve ter relação com a anterior.")
    print("Digite '0' para encerrar o jogo.")
    print("=======================================\n")

    palavra_anterior = None
    pontuacao = 0

    while True:
        palavra = input("Digite uma palavra: ").strip()

        if palavra == "0":
            print(f"Você encerrou o jogo. Sua pontuação: {pontuacao}")
            break

        if not palavra:
            print("Por favor, digite uma palavra válida.")
            continue

        valida, mensagem_erro = valida_palavra(palavra)
        if not valida:
            print(f"Você perdeu! {mensagem_erro}")
            print(f"Sua pontuação final: {pontuacao}")
            break

        if palavra_anterior is not None:
            print("Verificando relação...")
            if tem_relacao(palavra_anterior, palavra):
                print(f"Muito bem! As palavras '{palavra_anterior}' e '{palavra}' têm algo em comum.")
            else:
                print(f"Você perdeu! As palavras '{palavra_anterior}' e '{palavra}' não têm relação.")
                print(f"Sua pontuação final: {pontuacao}")
                break

        palavra_anterior = palavra
        pontuacao += 1
        print(f"Palavra aceita! Próxima rodada (Pontuação: {pontuacao})\n")

if __name__ == "__main__":
    # Tratamento para evitar quebra abrupta com Ctrl+C
    try:
        main()
    except KeyboardInterrupt:
        print("\nJogo encerrado. Até mais!")
        sys.exit(0)
