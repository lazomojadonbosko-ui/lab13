# Funksioni që kthen kategorinë e notës
def notat_në_fjalë(n) -> str:
    try:
        v = float(n)  # Përdorim float për të siguruar që vlera është numerike
    except ValueError:
        return "Jashtë intervalit"
    
    if v < 0 or v > 10:
        return "Jashtë intervalit"
    elif v < 5:
        return "Dobët"
    elif v <= 6.9:
        return "Mjaftueshëm"
    elif v <= 8.9:
        return "Mire"
    else:
        return "Shkëlqyeshëm"

# Funksioni që kontrollon nëse kodi është i saktë
def eshte_abonuar(kodi: str) -> bool:
    return kodi.strip().upper() == "TIK12"

# Pjesa kryesore e programit
if __name__ == "__main__":
    n = input("Nota: ")
    print(notat_në_fjalë(n))
    
    k = input("Kodi: ")
    print("Abonimi:", "Po" if eshte_abonuar(k) else "Jo")
