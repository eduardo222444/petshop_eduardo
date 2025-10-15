import random
 
class Jogador:
    def __init__(self,nome,classe):
        self.nome = nome
        self.classe = classe
        self.nivel = 1
        self.xp = 0
        self.xp_proximo_nivel = 100
        self.ouro = 50
        self.reliquias = 0
       
        if classe == "guerreiro":
            self.vida_max = 120
            self.mana_max = 30
            self.forca = 15
            self.defesa = 12
            self.agilidade = 6
            self.inteligencia = 4
        elif  classe == "mago":
            self.vida_max = 80
            self.mana_max = 100
            self.forca = 6
            self.defesa = 5
            self.agilidade = 8
            self.inteligencia = 15
        elif  classe == "elfo":
            self.vida_max = 100
            self.mana_max = 100
            self.forca = 10
            self.defesa = 8
            self.agilidade = 15
            self.inteligencia = 15
        else: #Classe arqueiro
            self.vida_max = 100
            self.mana_max = 50
            self.forca = 10
            self.defesa = 8
            self.agilidade = 15
            self.inteligencia = 7      
        self.vida = self.vida_max
        self.mana = self.mana_max
        self.inventario = {"poçao de vida": 4, "poçao de mana" : 4}
           
    def atacar(self):
        dano = self.forca + random.randint(1,10)
        return dano
   
    def usar_magia(self):
        if self.mana >= 15:
            self.mana -= 15
            ataque = random.randint(1,20)
            if ( ataque < 5):
                self.vida -= 10
                dano = ataque
                return dano
            else:
                dano = self.inteligencia + ataque
                return dano
        return 0
    def usar_item (self,item):
        if item in self.inventario and self.inventario[item] > 0:
            self.inventario[item] -= 1
            if item == "poçao de vida":
                cura = min(30, self.vida_max, self.vida)
                self.vida += cura
                return f"Você recuperou {cura} pontos da sua vida"
            elif item == "poçao de mana":
                mana_recuperada = min(30, self.mana_max, self.mana)
                self.mana += mana_recuperada
                return f"Você recuperou {mana_recuperada} pontos da sua mana"
        return "Item não disponivel"
   
    def ganhar_xp(self,xp):
        self.xp += xp
        if self.xp >= self.xp_proximo_nivel:
            self.subir_nivel()
    def subir_nivel(self):
        self.nivel  += 1
        self.xp = 10
        self.xp_proximo_nivel += 50
       
        self.vida_max += 20
        self.mana_max += 10
        self.forca += 2
        self.defesa += 2
        self.agilidade += 5
        self.inteligencia += 2
       
        self.vida = self.vida_max
        self.mana = self.mana_max
       
        print(f"PARABÉNS {self.nome} por subir de nivel {self.nivel}")
        print("Todos seus Atributos foram melhorados")
        print(" ")
        input("pressione enter para continuar...")
       
class Inimigo:
    def __init__(self,nome,vida,forca,xp_inimigo,ouro_inimigo):
        self.nome = nome
        self.vida = vida
        self.forca = forca
        self.xp_inimigo = xp_inimigo
        self.ouro_inimigo = ouro_inimigo
   
    def atacar(self):
        dano = self.forca + random.randint(1,10)
        return dano
   
def combate(jogador, inimigo):
   
    print("\n Combate Iniciado!!!")
    print(f"{jogador.nome} vs {inimigo.nome}")
    contador = 1
    while jogador.vida > 0 and inimigo.vida > 0:
        print(f"\n ---turno {contador}---")
        print(" ")
        contador +=1
        print(f"{inimigo.nome} : vida = {inimigo.vida} / {inimigo.vida_max}")
        print(" ")
        print(f"{jogador.classe} : {jogador.nome} : vida = {jogador.vida} / {jogador.vida_max}")
        print(" ")
        print(f"{jogador.classe} : {jogador.nome} : mana = {jogador.mana} / {jogador.mana_max}")
        print(" ")
       
        print("===========================")
        print("*  1 - Atacar             *")
        print("*  2 - magia (15 de mana) *")
        print("*  3 - Usar Item          *")
        print("*  4 - Fugir              *")
        print("===========================")
       
        escolha = input("escolha: ")
       
        match escolha:
            case 1:
                dano = jogador.atacar()
                inimigo.vida -= dano
                print(f"Ataque de {dano} dano no inimigo")
            case 2:
                dano = jogador.usar_magia()
                if dano > 0:
                    inimigo.vida -= dano
                    print(f"Ataque de {dano} dano magico no inimigo")
                else:
                    print("Mana insulficiente!")
            case 3:
                print("\n ---Itens disponiveis---")
                itens_disponiveis = []
                contador = 1
                for item, qtd in jogador.inventario.items():
                    if qtd > 0:
                        print(f"{contador}º {item} - ({qtd})")
                        itens_disponiveis.append(item)
                        contador+=1
                    if itens_disponiveis:
                        try:
                            escolha_item = int(input("Escolha o numero do item: ")) -1
                            if 0 <= escolha_item < len(itens_disponiveis):
                                item_escolhido = itens_disponiveis[escolha_item]
                                resultado = jogador.usar_item(item_escolhido)
                                print(resultado)
                            else:
                                print("\n ---item escolhido é invalido---")
                        except ValueError:
                            print("\n digite apenas numero")
                    else:
                        print("\n---Nenhum item disponivel no inventario---")
            case 4:
                if random.randint(1, 6) >=5:
                    print("\n você conseguir fugir do combate!")
                    return False
                else:
                    print("\n Você falhou e fugir do combate!")
        if Inimigo.vida > 0:
            dano_inimigo = inimigo.atacar()
            dano_recebido = max(1, dano_inimigo - jogador.defesa // 2)
            jogador.vida -= dano_recebido
            print(f"{inimigo.nome} causou {dano_recebido} de dano")
       
        if inimigo.vida <= 0:
            print(f"Você derrotou {inimigo.nome}!")
            jogador.ganhar_xp(inimigo.xp_inimigo)
            jogador.ganhar_ouro += inimigo.ouro_inimigo
            print(f"{Jogador.nome} ganhou {inimigo.xp_inimigo} xp e {inimigo.ouro_inimigo} noedas de ouro!")
           
        if jogador.vida <= 0:
            print("\n GAME OVER!!!")
            print("Você foi derrotado...")
            return False
    return True
 
def mostrar_status(jogador):
    print("\n *================================*")
    print(f"*  STATUS DO {jogador.nome}       *")
    print(f"*                                 *")
    print(f"*  Classe:{jogador.classe}        *")
    print(f"*  Nivel:{jogador.classe}         *")
    print(f"*  Vida:{jogador.classe}          *")
    print(f"*  Mana:{jogador.classe}          *")
    print(f"*  XP:{jogador.classe}            *")
    print(f"*  Ouro:{jogador.classe}          *")
    print(f"*  Agilidade:{jogador.classe}     *")
    print(f"*  inteligência:{jogador.classe}  *")
    print(f"*                                 *")
    print("*==================================*")
   
def vila_elder (jogador):
    print("\n *=================================================")
    print(" *                Vila Elder                         *")
    print(" * Caro viajante você chegou na vila de Elder        *")
    print(" * Ao longe você ve um ansião, e logo em seguida     *")
    print(" * Você nota que ele está vindo até você.            *")
    print(" *                                                   *")
    print("* Ansião Daren: Aventureiro! a nevoa está           *")
    print("* Consumindo nosso reino, essa nevoa sombria         *")
    print("* destroi tudo que toca, e nós precisamos de         *")
    print("* Sua ajuda!                                         *")
    print("*                                                    *")
    print("* Ansião Daren: Você precisa encontrar 3             *")
    print("* Relíquias da lua para salvar nosso reino!          *")
    print("* nos ajude e você será muito recompensado           *")
   
    print("\n *=================================================*")
    print("*                                                  *")
    print("*               Primeiro combate                   *")
    print("*                                                  *")
    print("*                 LADRÃO DE MÓRIA                  *")
    print("*==================================================*")
    input("pressione enter para continuar...")
    Ladrao = Inimigo("Ladrão de Mória", 30, 8, 30, 20)
   
    if combate(jogador, ladrao):
        if jogador.classe == "Guerreiro":
            jogador.forca += 5
            print("Você ganhou a espada de Mória roubada pelo ladrão muitos anos atrás (+5 de força)")
        elif jogador.classe == "Mago":
            jogador.inteligencia += 5
            print("Você ganhou o Cajado de carvalho élfico (+5 de inteligência)!")
        elif jogador.classe == "Elfo":
            jogador.agilidade += 2
            jogador.inteligencia += 3
            print("Você ganhou a adaga de Loki que permite ver além das barreiras da vida (+2 de agilidade e +3 de inteligência)!")
        else:
            jogador.agilidade += 4
            print("Você ganhou o arco de caça de longo alcance (+4 de agilidade)!")
        input("pressione enter para continuar...")
        return True
    return False
def menu_principal():
    print("\n *========================================*")
    print("*       Sombras do Reino Perdido            *")
    print("*       (1) - Novo Jogo                     *")
    print("*       (2) - Sair do Jogo                  *")
    print("\n *========================================*")
   
    escolha = int(input("Digite um numero:"))
    return escolha
 
print("\n==============================================")
print(" *           Criação do personagem             *")
print("================================================")
print("                                                ")
print("Digite o nome do personagem")
print(" ")
nome = input("Qual o nome do personagem: ")
print("\n==============================================")
print(" *         Escolha a classe do personagem    *")
print("==============================================")
print(" ")
print(" (1) - Guerreiro")
print(" (2) - Mago")
print(" (3) - Elfo")
print(" (4) - Arqueiro")
print(" ")
 
while True:
    classe = int(input("Qual o número da sua escolha: "))
    if classe == 1:
        classe_escolhida = "Guerreiro"
        break
    elif classe == 2:
        classe_escolhida = "Mago"
        break
    elif classe == 3:
        classe_escolhida = "Elfo"
        break
    elif classe == 4:
        classe_escolhida = "Arqueiro"
        break
    else:
        print("Escolha incorreta!!")
        print("Tente novamente.\n")
 
jogador = Jogador(nome, classe_escolhida)
 
print(f"\n{nome}, sua aventura está pronta para iniciar!!!")
mostrar_status(jogador)
 
input("\nPressione Enter para começar...")
  