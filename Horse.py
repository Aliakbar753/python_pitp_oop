class Horse:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def make_sound(self):
        print(self.name, "Neigh! neigh! of", self.breed)