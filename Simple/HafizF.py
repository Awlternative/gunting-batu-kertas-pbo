# Muhammad Hafiz Fansuri
# C030325130


class Musuh:
    def __init__(self):
        self.level = 1
        self.hp_awal = 10
        self.hp_sekarang = self.hp_awal
        self.hidup = True

        print("Musuh dipanggil")
        print("Darah awal:", self.hp_awal)
        print("Level:", self.level)

    def panggil_musuh_baru(self):
        self.hp_awal += 2
        self.hp_sekarang = self.hp_awal
        self.hidup = True
        self.level += 1

        print("Musuh dipanggil")
        print("Darah awal:", self.hp_awal)
        print("Level:", self.level)
        

    def musuh_damage(self, damage):
        self.hp_sekarang -= damage
        
        print("Musuh kena damage")
        print("Darah sekarang:", self.hp_sekarang)


        if self.hp_sekarang <= 0:
            self.hidup = False