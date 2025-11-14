class P_Principal:
    def __init__(self):
        self.vida = 100
        self.defesa = 50
        self.ataque = 10

    def Hud(self):
        print ("Vida:" + str(self.vida))
        print ("Defesa:" + str(self.defesa))
        print ("Ataque:" + str(self.ataque))
