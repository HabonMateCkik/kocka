print("\n1.feladat")
for i in range(40,61,5):
    print(i)

print("2.feladat")
for i in range(200, -1, -40):
    print(i,end=", ")

import random
print("\n3.feladat")
k=[]
u=30

for i in range(30):
    j=random.randint(-10,10)
    k.append(j)

n=int(input("Hányasával írjam ki a számokat:"))
for i in range(u):
    print(k[i],end=", ")
    if i%n==n-1:
        print()
    
print("\n5.feladat")
d=[]
for i in range(50):
    d.append(random.randint(2,12))
for i in range(50):
    print(f"{d[i]:2.0f}", end=" ")
    if i%10==9:
        print()

print("\n6.feladat")
szam=0
while szam<2 or szam>12:
    szam=int(input("Kérek egy számot (2-12-ig): "))
    if szam<2 or szam>12:
        print("Nem jó a szám")


print("\n7.feladat")
db=0
for i in range(50):
    if d[i]==szam:
        db+=1
print(f"A listában {db} db {szam}-s van")
