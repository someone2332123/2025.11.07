def feladat_2():
    szo = input("Szó: ")
    leghosszabb = szo
    while not (szo == "vége"):
        szo = input("Szó: ")
        if len(szo) > len(leghosszabb) and szo != "vége":
            leghosszabb = szo 
        print(leghosszabb)