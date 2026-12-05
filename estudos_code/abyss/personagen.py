class Personagen:
    def __init__(self, name, dano, vida, xp, ouro):
        self.name = name
        self.dano = dano
        self.vida = vida
        self.xp = xp
        self.ouro = ouro



def criar_personagem():
    nome = input("Digite o nome do personagem: ")
    dano = 7
    vida = 120
    xp = 0
    ouro = 60

    return Personagen(nome, dano, vida, xp, ouro)


personagem = criar_personagem()

