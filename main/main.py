def fasl_aniqla(oy):
    oy = oy.lower().strip()  # katta-kichik harflarga bog‘liq bo‘lmasin
    
    bahor = ["mart", "aprel", "may"]
    yoz   = ["iyun", "iyul", "avgust"]
    kuz   = ["sentabr", "oktabr", "noyabr"]
    qish  = ["dekabr", "yanvar", "fevral"]
    
    if oy in bahor:
        return "Bahor"
    elif oy in yoz:
        return "Yoz"
    elif oy in kuz:
        return "Kuz"
    elif oy in qish:
        return "Qish"
    else:
        return "Xato: Noto‘g‘ri oy nomi kiritildi!"

# Foydalanuvchidan input olish
oy_nomi = input("Oy nomini kiriting: ")
natija = fasl_aniqla(oy_nomi)
print(natija)
