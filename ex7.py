valores = []

# Leitura dos valores
while True:
    try:
        num = float(input("Digite um número (-1 para encerrar): "))
    except ValueError:
        print("Entrada inválida! Digite um número.")
        continue
    
    if num == -1:
        break
    valores.append(num)

# Verifica se a lista está vazia
if not valores:
    print("Nenhum valor foi informado.")
else:
    # Quantidade de valores
    print(f"\nQuantidade de valores lidos: {len(valores)}")

    # Valores na ordem informada
    print("Valores na ordem informada:", " ".join(map(str, valores)))

    # Valores na ordem inversa
    print("Valores na ordem inversa:", " ".join(map(str, valores[::-1])))

    # Soma dos valores
    soma = sum(valores)
    print(f"Soma dos valores: {soma}")

    # Média
    media = soma / len(valores)
    print(f"Média dos valores: {media}")

    # Valores acima da média
    acima_media = sum(1 for v in valores if v > media)
    print(f"Quantidade de valores acima da média: {acima_media}")
