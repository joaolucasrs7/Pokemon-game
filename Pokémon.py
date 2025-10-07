import copy
import random
import os
import time
import textwrap

class Pokemon:
    def __init__(self, nome, vida, atq1_nome, atq1_dano_min, atq1_dano_max, atq2_nome, atq2_dano_min, atq2_dano_max, descricao):
        self.nome = nome
        self.vida = vida
        self.ataques = [
            {"nome": atq1_nome, "min": atq1_dano_min, "max": atq1_dano_max},
            {"nome": atq2_nome, "min": atq2_dano_min, "max": atq2_dano_max}
        ]
        self.descricao = descricao
        
    def atacar(self, num_ataque):
        ataque = self.ataques[num_ataque]
        dano = random.randint(ataque["min"], ataque["max"])
        return dano
        
    def mostrar_pokemon(self):
        print(f"""{(len(self.nome) + 4) * '='}\n= {self.nome} =\n{(len(self.nome) + 4) * '='}\nVida: {self.vida}\nAtaques do {self.nome}:\n{30 * '='}""")     
        for i, ataque in enumerate(self.ataques, 1):
            print(f"{i}. {ataque['nome']} - Dano {ataque['min']}-{ataque['max']}")
        print(f"""{30 * '='}\nDescrição do {self.nome}: {self.descricao}""")
POKEMONS = {
"Blastoise": Pokemon("Blastoise", 250,
                    "Jato D'Água", 60, 85,
                    "Terremoto", 55, 80,
                    "Blastoise é um Pokémon com canhões de água em sua carapaça, " \
                    "que usa para lançar jatos poderosos capazes de perfurar aço. Sua concha é uma defesa robusta."),

"Flareon": Pokemon("Flareon", 240, 
                  "Chama Furacão", 60, 80,    
                  "Superaquecimento", 60, 80,    
                  "Flareon é um Pokémon do tipo Fogo, conhecido por sua pelagem avermelhada e sua habilidade de expelir chamas intensas."),

"Sceptile": Pokemon("Sceptile", 240, 
                  "Ciclone de Folhas", 60, 75,     
                  "Corte Supersônico", 40, 70,    
                  "Ele voa agilmente pela selva e usa as folhas afiadas em seus braços para abater suas presas."),

"Gengar": Pokemon("Gengar", 245, 
                  "Poltergeist", 40, 80,    
                  "Casa do Horror", 65, 85,
                  "Para roubar a vida so seu alvo, ele desliza para a sombra da presa e espera silenciosamente por uma oportunidade."),

"Vaporeon": Pokemon("Vaporeon", 200, 
                  "Revólver d'Água", 60, 100,    
                  "Aquaríete", 10, 110,    
                  "Vaporeon é um Pokémon do tipo Água, conhecido por sua aparência elegante e cauda semelhante à de uma sereia.")
}

iniciar = fim_batalha = 0

def limpar_tela():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def laco_erro():
    while True:
        tecla = input("Digite apenas números válidos, digite Enter pra tentar novamente... ")
        if tecla == "":
            break

def pokedex():
    while True:
        limpar_tela()
        print(f"{11 * '='}\n= POKÉDEX =\n{11 * '='}")
        for i, nome in enumerate(POKEMONS.keys(), 1):
            print(f"{i}. {nome}")
        print(f"{len(POKEMONS) + 1}. Voltar")
        try:
            escolha2 = int(input("Escolha uma das opções: "))
            if escolha2 in range (1, len(POKEMONS) + 1): 
                pokemon_escolhido = list(POKEMONS.keys())[escolha2 - 1]
                limpar_tela()
                POKEMONS[pokemon_escolhido].mostrar_pokemon()
                input("\nPressione Enter para voltar... ")
            elif escolha2 == len(POKEMONS) + 1:
                limpar_tela()
                break
            else:
                input("OPÇÃO INVÁLIDA! Clique Enter para tentar novamente... ")
        except ValueError:
            laco_erro()

def modos_de_jogo():
    while True:
        limpar_tela()
        print(f"{17 * '='}\n= MODOS DE JOGO =\n{17 * '='}")
        print(f"1. Jogador VS Jogador\n2. Jogador VS Máquina\n3. Voltar\n{17 * "="}")
        try:
            escolha3 = int(input("Escolha uma das opções: "))
            match escolha3:
                case 1:
                    jogador_vs_jogador()
                case 2:
                    jogador_vs_maquina()
                case 3:
                    break
                case _:
                    input("OPÇÃO INVÁLIDA! clique Enter pra tentar novamente... ")
        except ValueError:
            laco_erro()

def jogador_vs_jogador():
    global fim_batalha
    jogador_1 = jogador_2 = None
    while True:
        limpar_tela()
        print(f"{22* '='}\n= JOGADOR VS JOGADOR =\n{22* '='}")
        print(f"\n{24 * '='}\n= STATUS DOS JOGADORES =\n{24 * '='}")
        if jogador_1 == None:
            print("Pokémon do Jogador 1: Nenhum")
        else:
            print(f"Pokémon do Jogador 1: {jogador_1.nome}")
        if jogador_2 == None:
            print("Pokémon do Jogador 2: Nenhum")
        else:
            print(f"Pokémon do Jogador 2: {jogador_2.nome}")
        print(24 * '=')
        print(textwrap.dedent(f"""\
                              1. Jogador 1 escolhe \ troca o seu Pokémon
                              2. Jogador 2 escolhe \ troca o seu Pokémon
                              3. Começar a BATALHA!
                              4. Voltar"""))
        try:
            escolha4 = int(input("Escolha uma das opções: "))
            match escolha4:
                case 1:
                    jogador_1 = copy.deepcopy(escolher_pokemon(escolha4))
                case 2:
                    jogador_2 = copy.deepcopy(escolher_pokemon(escolha4))
                case 3:
                    if jogador_1 is None or jogador_2 is None:
                        input("Ambos os jogadores devem escolher um pokémon para a batalha! Clique Enter pra continuar... ")
                        limpar_tela()
                    else:
                        limpar_tela()
                        batalha("JOGADOR 1", "JOGADOR 2", jogador_1, jogador_2)
                case 4:
                   return
                case _:
                    input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
        except ValueError:
            laco_erro()
        if fim_batalha == 1:
            jogador_1 = jogador_2 = None
            fim_batalha = 0

def jogador_vs_maquina():
    global fim_batalha
    jogador = maquina = None
    while True:
        limpar_tela()
        print(f"{22* '='}\n= JOGADOR VS MÁQUINA =\n{22* '='}")
        print(f"\n{24 * '='}\n= STATUS DOS JOGADORES =\n{24 * '='}")
        if jogador == None:
            print("Pokémon do Jogador: Nenhum")
        else:
            print(f"Pokémon da Jogador: {jogador.nome}")
        if maquina == None:
            print("Pokémon da Máquina: Nenhum")
        else:
            print(f"Pokémon da Máquina: {maquina.nome}")
        print(24 * '=')
        print(textwrap.dedent(f"""\
                              1. Jogador escolhe \ troca o seu Pokémon
                              2. Máquina escolhe \ troca o seu Pokémon
                              3. Começar a BATALHA!
                              4. Voltar"""))
        try:
            escolha5 = int(input("Escolha uma das opções: "))
            match escolha5:
                case 1:
                    jogador = copy.deepcopy(escolher_pokemon(escolha5))
                case 2:
                    maquina = copy.deepcopy(escolher_pokemon_maquina())
                case 3:
                    if jogador is None or maquina is None:
                        input("Ambos devem ter um pokémon para a batalha! Clique Enter pra continuar... ")
                    limpar_tela()
                    batalha("JOGADOR", "MÁQUINA", jogador, maquina)
                case 4:
                   return
                case _:
                    input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
        except ValueError:
            laco_erro()
        if fim_batalha == 1:
            jogador = maquina = None
            fim_batalha = 0

def escolher_pokemon(escolha):
    while True:
        limpar_tela()
        print(f"{24 * '='}\n= POKÉMON DO JOGADOR {escolha} =\n{24 * '='}")
        for i, nome in enumerate(POKEMONS.keys(), 1):
            print(f"{i}. {nome}")
        print(f"{len(POKEMONS) + 1}. Voltar")
        try:
            escolha6 = int(input("Escolha o seu Pokémon: "))
            if escolha6 in range (1, len(POKEMONS) + 1):
                pokemon_escolhido = list(POKEMONS.keys())[escolha6 - 1]
                return POKEMONS[pokemon_escolhido]
            elif escolha6 == len(POKEMONS) + 1:
                return None
            else:
                input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
        except ValueError:
            laco_erro()

def batalha(nome1, nome2, jogador1, jogador2):
    global fim_batalha 
    atk_escolhido = -10
    loteria = random.randint(1, 2)
    if loteria == 1:
        jogada = jogador1
        adversario = jogador2
        nome_jogador = nome1
    else:
        jogada = jogador2
        adversario = jogador1
        nome_jogador = nome2
    while True:
        print(f"{11 * '='}\n= BATALHA =\n{11 *'='}")
        print(f"{nome1} > {jogador1.nome}: Vida: {jogador1.vida}")
        print(f"{nome2} > {jogador2.nome}: Vida: {jogador2.vida}")
        print(30 * '=')
        if jogada == jogador1:
            jogada = jogador2
            adversario = jogador1
            nome_jogador = nome2
        else: 
            jogada = jogador1
            adversario = jogador2
            nome_jogador = nome1
        if nome_jogador != "MÁQUINA":
            print(f"VEZ DO {nome_jogador}")
            print(textwrap.dedent(f"""\
                                  Ataques: 1. {jogada.ataques[0]['nome']}: Dano: {jogada.ataques[0]['min']} - {jogada.ataques[0]['max']}
                                           2. {jogada.ataques[1]['nome']}: Dano: {jogada.ataques[1]['min']} - {jogada.ataques[1]['max']}"""))
            try:
                atk_escolhido = int(input("Escolha o seu ataque: ")) - 1
                while atk_escolhido not in (0, 1) or atk_escolhido == -10:
                    input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
                    atk_escolhido = int(input("Escolha o seu ataque: ")) - 1
                dano = random.randint(jogada.ataques[atk_escolhido]['min'], jogada.ataques[atk_escolhido]['max'])
                adversario.vida -= dano
                print(f"\n{jogada.nome} usou: {jogada.ataques[atk_escolhido]['nome']} e causou: {dano} de dano em {adversario.nome}")
            except ValueError:
                while atk_escolhido == -10 and atk_escolhido not in (0, 1):
                    input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
                    atk_escolhido = int(input("Escolha o seu ataque: ")) - 1
        if jogada == jogador2:
            if nome2 == "MÁQUINA":
                atk_escolhido = random.randint(0, 1)
                dano = random.randint(jogador2.ataques[atk_escolhido]['min'], jogador2.ataques[atk_escolhido]['max'])
                jogador1.vida -= dano
                print(f"\n{jogador2.nome} usou: {jogador2.ataques[atk_escolhido]['nome']} e causou: {dano} de dano em {jogador1.nome}")
        if jogada == jogador1 and jogador2.vida <= 0:
            fim_batalha += 1
            limpar_tela()
            print(f"{jogador1.nome} VENCEU A BATALHA!!!")
            voltar = input("Digite Enter para voltar ao menu principal... ")
            limpar_tela()
            break
        elif jogada == jogador2 and jogador1.vida <= 0:
            fim_batalha += 1
            limpar_tela()
            print(f"{jogador2.nome} VENCEU A BATALHA!!!")
            voltar = input("Digite Enter para voltar... ")
            limpar_tela()
            break
        proximo_atk = input(f"\nDigite Enter para iniciar a próxima rodada... ")
        limpar_tela()

def escolher_pokemon_maquina():
    escolha7 = random.randint(0, 4)
    pokemon_escolhido = list(POKEMONS.keys())[escolha7]
    return POKEMONS[pokemon_escolhido]

def menu_principal():
    while True:
        while True:
            limpar_tela()
            print(f"{18 * '='}\n= POKÉMON BATTLE =\n{18 * '='}")
            print(textwrap.dedent(f"""\
            1. Modos de Jogo
            2. Ver Pokédex
            3. Sair
            {18 * '='}"""))
            try:
                escolha1 = int(input("Escolha uma das opções: "))
                if escolha1 in [1, 2, 3]:
                    limpar_tela()
                    break
                else:
                    input("OPÇÃO INVÁLIDA! Clique Enter pra tentar novamente... ")
            except ValueError:
                laco_erro()
        match escolha1:
            case 1:
                limpar_tela()
                modos_de_jogo()
            case 2:
                limpar_tela()
                pokedex()
            case 3:
                limpar_tela()
                print("Obrigado por jogar!")
                time.sleep(3)
                break
if iniciar == 0:
    menu_principal()