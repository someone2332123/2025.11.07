import random
def feladat_2():
    legnagyobb = 0
    for i in range(10):  
       dobas = random.randint(1, 6 )
       if dobas > legnagyobb:
           legnagyobb = dobas
    print(legnagyobb)

def feladat2_for_ciklussal():
    legnagyobb = 0
    i = 0
    while i < 10:
        dobas = random.randint(1, 6)
        if dobas > legnagyobb:
            legnagyobb = dobas
        print(dobas, end=" ")
        i += 1
    print(f"\nA legnagyobb dobás: {legnagyobb}")


def feladat3():
    for i in range (8):
        fejiras = random.randint(1, 2)
        if fejiras == 1:
            print("fej", end=" ")
        else:
            print("írás", end=" ")
        
def feladat4():
    osszeg = 0 
    n = int(input("Hány számot fogsz megadni?"))
    for i in range(n):
            szam = int(input("Egész szám: "))
            osszeg += szam
    print(f"A számok összege: {osszeg}")