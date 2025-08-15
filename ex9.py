import requests

# Dicionário para traduzir siglas para nomes completos
moedas_nomes = {
    "USD": "dólares americanos",
    "EUR": "euros",
    "GBP": "libras esterlinas",
    "JPY": "ienes japoneses",
    "AUD": "dólares australianos",
    "CAD": "dólares canadenses",
    "CHF": "francos suíços",
    "CNY": "yuans chineses",
    "ARS": "pesos argentinos"
}

# Solicita a sigla da moeda ao usuário
sigla = input("Digite a sigla da moeda (ex: USD, EUR, GBP): ").upper()

# Faz requisição à API
url = "https://api.exchangerate-api.com/v4/latest/BRL"
response = requests.get(url)

# Verifica se a requisição foi bem sucedida
if response.status_code == 200:
    dados = response.json()
    
    # Verifica se a moeda existe nos dados
    if sigla in dados["rates"]:
        valor = dados["rates"][sigla]
        nome_moeda = moedas_nomes.get(sigla, f"({sigla})")
        
        print(f"O Real vale {valor:.2f} {nome_moeda}.")
    else:
        print("Sigla de moeda não encontrada na API.")
else:
    print("Erro ao acessar a API de cotações.")
