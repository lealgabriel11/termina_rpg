from random import randint

class Jogador:
    def __init__(self,vida_jogador: int ,dano_jogador: int):

        
        self.vida_max = vida_jogador
        self.vida = self.vida_max
        self.dano = dano_jogador
        self.estado_defesa = False
    
    
    
    def ataque(self):
        dados = randint(1,15)
        print("jogador atacou!")
        
        return self.dano + dados


    def alterar_vida_max(self,acrescimo_descrecimo):
        
        self.vida_max = max(1, self.vida_max + acrescimo_descrecimo)
        self.vida = self.vida_max
        
    
    
    
    def defesa(self):

        if self.estado_defesa == False:
            print("jogador entrou em postura defensiva!")
            self.estado_defesa = True

        else:
            print("ja esta defendendo")


    def receber_dano(self,dano_recebido):

        if self.estado_defesa:
            dano_total = int(dano_recebido / 2 )
            self.estado_defesa = False

        else:
            dano_total = dano_recebido 

        self.vida -= dano_total
        
        print(f"jogador recebeu {dano_total} de dano")

    def recuperar_vida(self,cura_recebida,item_usado):

        if (cura_recebida + self.vida) >= self.vida_max:
            cura_aplicada =  self.vida_max - self.vida 

        else:
            cura_aplicada = cura_recebida


        self.vida += cura_aplicada 
        print(f"jogador recuperou {cura_aplicada} de vida, usando {item_usado}")
    
class Monstro:
    def __init__(self,vida_monstro,dano_monstro):
        self.vida = vida_monstro
        self.vida_max = vida_monstro
        self.dano = dano_monstro


    def ataque(self):
        dados = randint(1,9)
        print("monstro atacou!")
        
        return  self.dano + dados
    

    def receber_dano(self,dano_recebido):
        self.vida -= dano_recebido

        print(f"monstro recebeu {dano_recebido} de dano")
