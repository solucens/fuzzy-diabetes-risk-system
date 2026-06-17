def hitung_fuzzy(umur, bmi, gula, aktivitas):

    skor = 0

    # UMUR
    if umur <= 40:
        skor += 20
    elif umur <= 60:
        skor += 50
    else:
        skor += 80


    # BMI
    if bmi <= 25:
        skor += 20
    elif bmi <= 32:
        skor += 50
    else:
        skor += 80


    # GULA
    if gula <= 120:
        skor += 20
    elif gula <= 180:
        skor += 50
    else:
        skor += 80


    # AKTIVITAS
    if aktivitas >= 6:
        skor -= 20
    elif aktivitas >= 2:
        skor += 10
    else:
        skor += 30


    z = skor / 4


    if z < 40:
        kategori = "RENDAH"

    elif z < 70:
        kategori = "SEDANG"

    else:
        kategori = "TINGGI"


    interpretasi = (
        f"Anda memiliki risiko diabetes\n"
        f"dalam kategori {kategori}."
    )

    return kategori, round(z, 2), interpretasi
