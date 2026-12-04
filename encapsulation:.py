class Ordinateur:
    def __init__(self, nom, ram, en_panne=False):
        self._nom = nom
        self._ram = ram
        self._en_panne = en_panne

    def get_nom(self):
        return self._nom

    def get_ram(self):
        return self._ram

    def est_en_panne(self):
        return self._en_panne

    def set_ram(self, ram):
        if ram <= 0:
            return False
        self._ram = ram
        return True

    def __str__(self):
        etat = "en panne" if self._en_panne else "OK"
        return f"{self._nom} - {self._ram} Go - {etat}"
    
pc1 = Ordinateur("PC1", 8)
pc2 = Ordinateur("PC2", 16, True)
pc3 = Ordinateur("PC3", 32)

print(pc1)
print(pc2)
print(pc3)

for val in [16, 0, -4]:
    ok = pc1.set_ram(val)
    print(f"set_ram({val}) -> {ok} | RAM : {pc1.get_ram()}")
    
class Salle:
    def __init__(self, nom: str, capacite_max: int):
        self.nom = nom
        self.capacite_max = capacite_max
        self.postes = []    