from HafizF import Musuh

musuh = Musuh()

def cek_menang_level():
    if musuh.hidup == False:
        musuh.panggil_musuh_baru() # <-Tambah HP musuh +2

        #Tambah base_damage player +1

def menang(damage):
    musuh.musuh_damage(damage)

    #Tambah Streak disini
    
    cek_menang_level()


menang(5)

menang(5)
menang(5)
menang(5)
menang(5)