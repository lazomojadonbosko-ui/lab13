# Funksioni që përshëndet
def pershendetje():
    print("Mirë se erdhe në Lab 13!")

# Funksioni që kthen temperaturën në Fahrenheit
def celsius_ne_fahrenheit(c):
    return c * 9/5 + 32

# Pjesa kryesore e programit
if __name__ == "__main__":
    pershendetje()
    print(celsius_ne_fahrenheit(25))
