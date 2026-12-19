from battle_rpg import *
import random as r

class jornada:
    def __init__(self):
        self.ini = True
        
        self.cenas_inicial = [
            "Um aventureiro sonha em encontrar grandes riquezas e parte rumo a uma floresta escura, conhecida por seus perigos e tesouros escondidos.",
            
            "Um aventureiro busca tesouros lendários em um vasto deserto, onde poucos viajantes conseguem sobreviver.",
            
            "Um aventureiro escala montanhas geladas em busca de uma cidade perdida, que dizem estar repleta de riquezas.",
            
            "Um aventureiro explora as ruínas de um antigo reino, atraído pelas lendas de um tesouro real.",
            
            "Um aventureiro atravessa um pântano sombrio à procura de pedras preciosas escondidas em suas profundezas. "
            ]

        self.cenas_aleatorias = {
            "luta":{
                "tipo": "batalha",
                "texto": "o aventureiro avista algo se movendo na sua direção ao longe, apos alguns instantes, uma criatura esta diante dele!",
                "dificuldade": 1
                },
            
            "vida":{
                
                "tipo": "melhoria",
                "texto": "o aventureiro encontra uma poção no chão.",
                "dificuldade": 2,
                "efeitos": {"sucesso":20, "fracasso": -10},
                "texto_sucesso": "o aventureiro se sente revitalizado, ganhando +20 de vida permanente",
                "texto_fracasso": "o aventureiro se sente estranho, perdendo 10 de vida permanente"
             
            }
            
        }
        
    
    def __str__(self):
        return "narrador"
    
    
    def cenario(self):
        if self.ini == True:
            cena_inicial_texto = r.choice(self.cenas_inicial)
            self.soletrar(f"{self}: {cena_inicial_texto}")
            self.ini = False
            
        else:
            numero_aleatorio = r.randint(0,10)
            if numero_aleatorio > 5:
                self.soletrar(f"{self}: {self.cenas_aleatorias["luta"]["texto"]}")
                
                escolha = input("voce deseja batalhar, S/N: ").lower()
                
                if escolha == "s":
                    sistema_batalha.batalha()
                    sleep(1)
            else:
                self.soletrar(f"{self}:{self.cenas_aleatorias["vida"]["texto"]}")
                escolha = input("voce deseja tomar a poção, S/N").lower()
                
                if escolha == "s":
            
                    chance = [1,2]
                    print(player.vida_max)
                    sleep(2)
                    if r.choice(chance) == 1:
                        player.alterar_vida_max(self.cenas_aleatorias["vida"]["efeitos"]["sucesso"])
                        self.soletrar(f"{self}: {self.cenas_aleatorias["vida"]["texto_sucesso"]}")

                    else:
                        player.alterar_vida_max(self.cenas_aleatorias["vida"]["efeitos"]["fracasso"])
                        self.soletrar(f"{self}: {self.cenas_aleatorias["vida"]["texto_fracasso"]}")
                    
                    print(player.vida_max)
                    sleep(2)
                    
                        
    
    def limpar_tela(self):
        if os.name == "nt":

            comando = "cls"
        else:
            comando = "clear"

        os.system(comando)
    
    
    
    def soletrar(self,texto: str):
        palavra_separada = []

        for letra in texto:
            palavra_separada.append(letra)

            if letra == ",":
                sleep(0.1)

            elif letra =="\n":
                sleep(0.3)

            else:
                sleep(0.05)
            
            self.limpar_tela()
            print("".join(palavra_separada))
            

    
narrador = jornada()


player = Jogador(dano_jogador=r.randint(15,20), vida_jogador=r.randint(150,200))

inimigo = Monstro(vida_monstro=r.randint(100,150), dano_monstro=r.randint(15,25))

sistema_batalha = Sistema(jogador=player, monstro=inimigo)

while True:
    narrador.cenario()
    sleep(5)



                                                             