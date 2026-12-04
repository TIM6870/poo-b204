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