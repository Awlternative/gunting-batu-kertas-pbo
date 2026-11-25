# Muhammad Hafiz Fansuri
# C030325130

#atk_awal = base_atk
#hp_awal = basse_hp

class Enemy:
    def __init__(self, base_atk, base_hp):
        self.level = 1
        self.hidup = True
        
        self.atk_awal = base_atk
        self.streak = 0 

        self.hp_awal = base_hp
        self.hp_sekarang = self.hp_awal

        print("Musuh dipanggil")
        print("Darah awal:", self.hp_awal)
        print("Level:", self.level)

    def panggil_musuh_baru(self):
        self.hp_awal += 1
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
            return self.kalah()

    def hitung(self):
        if self.level >= 11:
            if self.streak < 2:
                return self.atk_awal
            return self.atk_awal * 2
        else:
            self.streak = 0
            return self.atk_awal
       
    def kalah(self):
        return self.panggil_musuh_baru()

    def menang(self):
        return self.hitung()