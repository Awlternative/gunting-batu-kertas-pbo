class SistemLevel:

    def __init__(self):
        self.level = 1
        self.xp = 0
        self.xp_dibutuhkan = 100

    def tambah_xp(self, jumlah):
        self.xp += jumlah
        print(f"[+{jumlah} XP] Total XP: {self.xp}/{self.xp_dibutuhkan}")
        self.cek_naik_level()

    def cek_naik_level(self):
        while self.xp >= self.xp_dibutuhkan:
            self.xp -= self.xp_dibutuhkan
            self.level += 1
            self.xp_dibutuhkan += 50
            print(
                f"🎉 SELAMAT! Kamu naik ke LEVEL {self.level}! (Target XP berikutnya: {self.xp_dibutuhkan})"
            )

    def tampilkan_status(self):
        print(
            f"📊 Status -> Level: {self.level} | XP: {self.xp}/{self.xp_dibutuhkan}"
        )
