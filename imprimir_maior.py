

produtos = {"sapato": 120, "bota": 250, "sandália": 80, "Cinto": 35}

maior_preco = 0

produto_caro = ""

for produto, preco in produtos.items():
    if preco > maior_preco:
        maior_preco = preco
        produto_caro = produto

print(f"Mais caro: {produto_caro} (R$ {maior_preco})")
