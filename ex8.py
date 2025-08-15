import requests

def obter_dados_pais(nome_pais):
    url = f"https://restcountries.com/v3.1/name/{nome_pais}"
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        # Pegando apenas o primeiro resultado
        pais = dados[0]

        # Nome
        nome = pais["name"]["common"]

        # Línguas
        linguas = ", ".join(pais.get("languages", {}).values())

        # Região e sub-região
        regiao = pais.get("region", "Desconhecida")
        subregiao = pais.get("subregion", "Desconhecida")

        # Capital
        capital = ", ".join(pais.get("capital", ["Desconhecida"]))

        # Moeda
        moedas = pais.get("currencies", {})
        for codigo, info in moedas.items():
            sigla_moeda = codigo
            nome_moeda = info.get("name", "Desconhecida")
            simbolo_moeda = info.get("symbol", "N/A")
            break  # Só pega a primeira moeda

        # Países vizinhos
        fronteiras = ", ".join(pais.get("borders", [])) if "borders" in pais else "Nenhum"

        # Exibição
        print(f"🌍 Nome: {nome}")
        print(f"🗣 Línguas: {linguas}")
        print(f"📍 Região: {regiao}, Sub-região: {subregiao}")
        print(f"🏛 Capital: {capital}")
        print(f"💰 Moeda: {sigla_moeda} - {nome_moeda} ({simbolo_moeda})")
        print(f"🗺 Fronteiras: {fronteiras}")

    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar API: {e}")
    except (KeyError, IndexError) as e:
        print("Não foi possível encontrar as informações para o país informado.")

if __name__ == "__main__":
    pais_input = input("Digite o nome do país (em inglês, ex: brazil, italy, japan): ").strip().lower()
    obter_dados_pais(pais_input)
