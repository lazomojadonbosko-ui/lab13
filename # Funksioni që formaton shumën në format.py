# Funksioni që formaton shumën në formatin e duhur
def format_lek(vlera: float) -> str:
    return f"{vlera:,.2f} Lek"

# Pjesa kryesore e programit
if __name__ == "__main__":
    sh = float(input("Shuma: "))
    print(format_lek(sh))
