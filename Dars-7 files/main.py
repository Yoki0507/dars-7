# 1 topshiriq
nmadir=input("Matn kiriting: ")
with open("text.txt", "w") as fayl:
    fayl.write(nmadir)
# 2 topshiriq
with open("niga.txt","r") as fayl:
    print(fayl.read())
# 3 topshiriq
with open("text.txt", "a") as fayl:
    fayl.write("\nbu yangi qator")
with open("text.txt", "r") as fayl:
    print(fayl.read())
# 4 topshiriq
with open("mistar.txt", "r") as fayl:
    matn=fayl.read()
sozlar=matn.split()
for soz in sozlar:
    if len(soz)>5:
        print(soz)
# 5 topshiriq
with open("text.txt", "r") as fayl:
    qatorlar=fayl.readlines()
print(qatorlar)
# -----------------------------------------------------------------------------------------------------------------------------------------
# 1 topshiriq
matn=input("Faylga yoziladigan matn: ")
with open("gogle.txt", "w") as fayl:
    fayl.write(matn)
# 2 topshiriq
with open("text.txt", "r") as fayl:
    matn=fayl.read()
print(matn.upper())
# 3 topshiriq
# -
# 4 topshiriq
with open("text.txt", "r") as fayl:
    fayl.seek(0)
    matn=fayl.read()
for soz in matn.split():
    if len(soz)>5:
        print(soz)
# 5 topshiriq
with open("text.txt", "a") as fayl:
    fayl.write("\nyangi qo'shilgan ma'lumot")
with open("text.txt", "r") as fayl:
    print(fayl.read())
