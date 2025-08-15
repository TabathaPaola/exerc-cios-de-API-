# Tabela de preços (código: (produto, preço))
cardapio = {
    100: ("Cachorro Quente", 1.20),
    101: ("Bauru Simples", 1.30),
    102: ("Bauru com ovo", 1.50),
    103: ("Hambúrguer", 1.20),
    104: ("Cheeseburguer", 1.30),
    105: ("Refrigerante", 1.00)
}

total_geral = 0

print("CARDÁPIO:")
for codigo, (nome, preco) in cardapio.items():
    print(f"{codigo} - {nome:15} R$ {preco:.2f}")

print("\nDigite 0 para encerrar o pedido.\n")

while True:
    codigo = int(input("Digite o código do item: "))
    
    if codigo == 0:
        break  # encerra o pedido
    
    if codigo not in cardapio:
        print("Código inválido. Tente novamente.")
        continue
    
    quantidade = int(input("Digite a quantidade: "))
    nome, preco = cardapio[codigo]
    valor_item = preco * quantidade
    total_geral += valor_item
    
    print(f"{nome} -> {quantidade} x R$ {preco:.2f} = R$ {valor_item:.2f}\n")

print(f"Total do pedido: R$ {total_geral:.2f}")
