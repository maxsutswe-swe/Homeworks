#1-tapsirma

try:
    age = int(input("Jasinizdi kiritin': "))
    print(f"Sizdin' jasin'iz: {age}")
except:
    print("Xatelik: Iltmas, jasin'iz tek san bolsi")

#2-tapsirma
a = int(input("Birinshi sandi kiritin': "))
b = int(input("Ekinshi sandi kiritin': "))

try:
    c = a / b
    print(f"Na'tiyje: {c}")
except ZeroDivisionError:
    print("Xatelik: Sandi 0 ge bo'liw mumkin emes!")

#3-tapsirma
mevalar = ["olma", "banan", "anor", "uzum", "Shaftoli"]

try:
    index = int(input("List indeksini kiriting: "))
    print("Tanlangan element:", mevalar[index])
except IndexError:
    print("Bunday index mavjud emas! 0 dan 4 gacha son kiriting.")
except ValueError:
    print("Iltimos, matn emas, faqat butun son kiriting!")

#4-tapsirma
jil = 2026

try:
    tuwilgan_jil = int(input("Tuwilgan jilin'izdi kiritin': "))

    if tuwilgan_jil > jil:
        print("Tug'ilgan yil noto'g'ri!")
    else:
        jas = jil - tuwilgan_jil
        print("Sizdin' jasin'iz:", jas)
except ValueError:
    print("Xatelik: Jilni san menen kiritin'!")

#5-tapsirma

qiymatlar = ["a", "3", "4", "0", "a"]

for i in qiymatlar:
    try:
        san = int(i)
        natiyje = 100 // san
        print(f"100 // {san} = {natiyje}")
    except ValueError:
        print(f"'{i}' - INT ge ozgertip bolmaydi!")
    except ZeroDivisionError:
        print("0 ge bo'liwge bolmaydi!")