class PetShop:
    def __init__(self, nome):
        self.nome = nome
        self.animais = []
        self.clientes = []
        self.vendidos = []  # Animais vendidos
    
    def adicionar_animal(self, animal):
        self.animais.append(animal)
    
    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)
    
    def vender_animal(self, nome_animal, nome_cliente):
        # Buscar animal disponível
        animal_vendido = None
        for animal in self.animais:
            if animal.nome.lower() == nome_animal.lower():
                animal_vendido = animal
                break
        
        if not animal_vendido:
            return f"Animal '{nome_animal}' não encontrado ou já vendido."
        
        # Buscar cliente
        cliente_encontrado = None
        for cliente in self.clientes:
            if cliente.nome.lower() == nome_cliente.lower():
                cliente_encontrado = cliente
                break
        
        if not cliente_encontrado:
            return f"Cliente '{nome_cliente}' não encontrado."
        
        # Vender
        cliente_encontrado.adicionar_compra(animal_vendido)
        self.animais.remove(animal_vendido)
        self.vendidos.append((animal_vendido, cliente_encontrado))
        
        return f"Venda realizada! {animal_vendido.nome} vendido para {cliente_encontrado.nome}"
    
    def listar_animais_disponiveis(self):
        if not self.animais:
            return "Nenhum animal disponível no momento."
        result = "=== ANIMAIS DISPONÍVEIS ==="
        for animal in self.animais:
            tipo = type(animal).__name__
            result += f"\n{animal.nome} ({tipo}) - {animal.idade} ano(s) - R$ {animal.get_preco():.2f}"
        return result
    
    def relatorio_vendas(self):
        if not self.vendidos:
            return "Nenhuma venda realizada até o momento."
        
        relatorio = "=== RELATÓRIO DE VENDAS ===\n"
        total = 0
        for animal, cliente in self.vendidos:
            relatorio += f"{animal.nome} ({type(animal).__name__}) vendido para {cliente.nome} - R$ {animal.get_preco():.2f}\n"
            total += animal.get_preco()
        relatorio += f"\nTotal faturado: R$ {total:.2f}"
        return relatorio