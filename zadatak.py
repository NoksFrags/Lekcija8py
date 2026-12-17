class Knjiga:
    def __init__(self, naslov, autor, broj_stranica):
        self.naslov = naslov
        self.autor = autor
        self.broj_stranica = broj_stranica
        self.procitane_stranice = 0  

    def prikazi_info(self):
        print(f"Naslov: {self.naslov}")
        print(f"Autor: {self.autor}")
        print(f"Broj stranica: {self.broj_stranica}")
        print(f"Pročitane stranice: {self.procitane_stranice}")

    def citaj(self, stranice):
        self.procitane_stranice += stranice

    def preostalo_stranica(self):
        preostalo = self.broj_stranica - self.procitane_stranice
        print(f"Preostalo stranica: {preostalo}")

knjiga1 = Knjiga("Python Programming", "John Doe", 300)
knjiga1.prikazi_info()
knjiga1.citaj(50)
knjiga1.preostalo_stranica()
