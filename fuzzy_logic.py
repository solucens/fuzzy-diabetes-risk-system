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
    if bmi < 25:
        skor += 20
    elif bmi < 30:
        skor += 50
    else:
        skor += 80


    # GULA DARAH
    if gula < 100:
        skor += 20
    elif gula < 200:
        skor += 50
    else:
        skor += 80


    # AKTIVITAS FISIK
    if aktivitas >= 6:
        skor += 0
    elif aktivitas >= 2:
        skor += 20
    else:
        skor += 40


    # Normalisasi ke 0–100
    z = (skor / 280) * 100


    # KATEGORI
    if z < 35:
        kategori = "RENDAH"

    elif z < 65:
        kategori = "SEDANG"

    else:
        kategori = "TINGGI"


    interpretasi = (
        f"Anda memiliki risiko diabetes "
        f"dalam kategori {kategori}."
    )

    return kategori, round(z, 2), interpretasi