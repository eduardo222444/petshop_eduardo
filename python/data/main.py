from models.animal import Animal
from models.cachorro import Cachorro
from models.gato import Gato
from models.passaro import Passaro
from models.cliente import Cliente
from models.petshop import PetShop

def menu():
    pet_shop = PetShop("Bichinhos & Cia")

    while True:
        print("\n=== PET SHOP SYSTEM ===")
        print("1. Cadastrar Animal")
        print("2. Cadastrar Cliente")
        print("3. Vender Animal")
        print("4. Listar Animais Disponíveis")
        print("5. Relatório de Vendas")
        print("6. Sair")
        escolha = input("Escolha: ").strip()

        if escolha == '1':
            print("Tipos de animal: 1-Cachorro, 2-Gato, 3-Pássaro")
            tipo = input("Tipo de animal: ").strip()
            nome = input("Nome: ").strip()
            idade = input("Idade (anos): ").strip()
            preco = input("Preço: ").strip()

            try:
                idade = int(idade)
                preco = float(preco)
            except:
                print("Idade e preço devem ser números válidos.")
                continue

            if tipo == '1':
                animal = Cachorro(nome, idade, preco)
            elif tipo == '2':
                animal = Gato(nome, idade, preco)
            elif tipo == '3':
                animal = Passaro(nome, idade, preco)
            else:
                print("Tipo inválido.")
                continue
            pet_shop.adicionar_animal(animal)
            print(f"{tipo} cadastrado com sucesso.")

        elif escolha == '2':
            nome = input("Nome do cliente: ").strip()
            telefone = input("Telefone: ").strip()
            cliente = Cliente(nome, telefone)
            pet_shop.cadastrar_cliente(cliente)
            print("Cliente cadastrado com sucesso.")

        elif escolha == '3':
            nome_animal = input("Nome do animal: ").strip()
            nome_cliente = input("Nome do cliente: ").strip()
            resultado = pet_shop.vender_animal(nome_animal, nome_cliente)
            print(resultado)

        elif escolha == '4':
            print(pet_shop.listar_animais_disponiveis())

        elif escolha == '5':
            print(pet_shop.relatorio_vendas())

        elif escolha == '6':
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()