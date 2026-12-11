from actors_rpg import Jogador,Monstro
from time import sleep
import os 

items = {
    1:{
        "quantidade": 1,
        "nome": "Pão",
        "descricao": "Recupera media quantidade de vida.",
        "cura": 20,
    },

    2:{
        "quantidade": 1,
        "nome": "Poção",
        "descricao": "Recupera alta quantidade de vida.",
        "cura": 30,
    },

    3:{
        "quantidade": 1,
        "nome": "Água",
        "descricao": "Recupera baixa quantidade de vida.",
        "cura": 1,
    },
}

#sistema de batalha rpg         
class Sistema:
    def __init__(self,jogador: object,monstro: object):
        self.jogador = jogador
        self.monstro = monstro

        #TRUE = vez do jogador, FALSE = vez do monstro
        self.turno = True

    def hud_vida(self):    
        print(f"JOGADOR-HP: {self.jogador.vida}/{self.jogador.vida_max}, MONSTRO-HP: {self.monstro.vida}/{self.monstro.vida_max}")

    def batalha(self):
        while self.jogador.vida > 0 and self.monstro.vida > 0:

            os.system("cls")
            self.hud_vida()

            if self.turno == True:
                
                print("TURNO JOGADOR")
                self.turno_jogador()

            else:
                
                print("TURNO MONSTRO")
                self.turno_monstro()
            

        if self.jogador.vida <= 0:
            print("monstro ganhou!")

        else:
            print("jogador venceu!")



    def turno_jogador(self):
        try:
            
            sleep(1)
            opc = int(input("ataque-1, defesa-2, items-3: "))

    
            if opc == 1:
                dano_causado = self.jogador.ataque()
                sleep(1)

                self.monstro.receber_dano(dano_causado)
                sleep(2)
                self.turno = False
                    
                    
            elif opc == 2:
                self.jogador.defesa()
                sleep(1)
                self.turno = False
                
            elif opc == 3:
                self.inventario()
                sleep(1)
                self.turno = False
                
            else:
                print("coloque uma tecla valida")


            sleep(1)

        except Exception as error:
            print(f"ocorreu o error: {error}")
            sleep(4)

 
    def turno_monstro(self):
        sleep(1)
        
        dano_causado = self.monstro.ataque()
        sleep(1)

        self.jogador.receber_dano(dano_causado)
        sleep(3)

        self.turno = True

    def  inventario(self):
        while True:
            try:
                os.system("cls")
                self.hud_vida()

                for  i in items:
                    print(f"{i}: {items[i]["nome"]}, quantidade:{items[i]["quantidade"]}")

                  
                escolha = int(input("digite o nome do item: "))
                            
                if items[escolha]["quantidade"] >= 1:
        
                    self.jogador.recuperar_vida(items[escolha]["cura"], items[escolha]["nome"])
            
                    items[escolha]["quantidade"] -= 1
                    break
        
                else:
                    
                    print("item selecionado nao possui quantidade suficiente") 
                    sleep(2)
                    

            except Exception as error:
                
                if isinstance(error,ValueError):
                    print("insirar uma opção valida!")
                else:
                    print(error)
                sleep(2)

   


player = Jogador(dano_jogador=15, vida_jogador=200)

inimigo = Monstro(vida_monstro=100, dano_monstro=20)

sistema_batalha = Sistema(jogador=player, monstro=inimigo)


batalhar = input("voce deseja batalhar, S/N: ").lower()

if batalhar == "s":
    sistema_batalha.batalha()
    

                                                                                                       

