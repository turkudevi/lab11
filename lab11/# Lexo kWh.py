# Lexo kWh
kWh = int(input("kWh: "))

# Kontrollo nëse kWh është negativ
if kWh < 0:
    print("Gabim: Vlera e kWh nuk mund të jetë negative.")
else:
    # Llogarit energjinë sipas intervaleve të çmimeve
    if kWh <= 100:
        tarifa = 8
    elif kWh <= 300:
        tarifa = 12
    else:
        tarifa = 15

    # Llogarit energjinë
    shuma = tarifa * kWh
    # Shto taksën fikse
    total = shuma + 120

    # Etiketa nëse konsumimi është i lartë
    if total > 5000:
        etiketa = "Konsum i lartë"
    else:
        etiketa = "Konsum i zakonshëm"

    # Shfaq rezultatet
    print(f"Energjia (Lek): {tarifa} * {kWh} = {shuma}")
    print(f"Taksa fikse: 120")
    print(f"Totali: {total}")
    print(f"Etiketa: {etiketa}")
