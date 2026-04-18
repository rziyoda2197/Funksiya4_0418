#1
def unikal(royxat):
    return [x for x in royxat if royxat.count(x) == 1]

#2
def birlashtir(matn1, matn2):
    return matn1 + matn2

#3
def tozalash(matn):
    return matn.strip()

#4
def title_qil(matn):
    return matn.title()

#5
def daraja(son, n):
    return son ** n
