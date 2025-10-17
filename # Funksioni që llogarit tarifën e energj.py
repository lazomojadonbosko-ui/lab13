# Funksioni që llogarit tarifën e energjisë
def tarifa_energji(kwh: int) -> int:
    if kwh < 0:
        return -1  # Gabim nëse vlera është negative
    
    if kwh <= 100:
        tarifa = 8
    elif kwh <= 300:
        tarifa = 12
    else:
        tarifa = 15

    energjia = tarifa * kwh
    return energjia + 120  # Shto taksën fikse

# Pjesa kryesore e programit
if __name__ == "__main__":
    k = int(input("kWh: "))
    tot = tarifa_energji(k)
    
    if tot == -1:
        print("Vlerë e pavlefshme")
    else:
        print("Totali:", tot)
