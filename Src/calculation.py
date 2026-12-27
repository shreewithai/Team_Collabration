def calculate():
    si = (1000 * 5 * 2) / 100
    print("SI:", si)

    ci = 1000 * (1 + 5/100)**2 - 1000
    print("CI:", round(ci, 2))

calculate()