
print("=" * 50)
print("Cadastro de produtos")
print("="* 50)

class produto:
    def __init__(self, produto, preco, estoque):
        
        self.produto = produto
        self.preco = preco
        self.estoque = estoque
        
    def vender(self, quantidade):
        if quantidade >= self.estoque:
            self.estoque -= quantidade
            print(f"Vendeu {quantidade} de {self.estoque} ")
        else:
            print("Não vendeu o produto")   
    
    def repor(self, quantidade):
        self.estoque += quantidade
        print(f" repôs {quantidade} de {self.estoque}")
        
tv = produto("TV", 499.99, 10)
print(f"Produto: {tv.produto}")
print(f"Preço: R${tv.preco}")
print(f"Estoque: {tv.estoque}")

tv.vender(3)
tv.repor(5)