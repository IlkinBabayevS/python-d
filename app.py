# 1. İstifadəçidən iki ədəd al, hansının böyük olduğunu ekrana yazdır
a = int(input("Birinci ədədi daxil edin: "))
b = int(input("İkinci ədədi daxil edin: "))

if a > b:
    print("Ən böyük ədəd:", a)
elif b > a:
    print("Ən böyük ədəd:", b)
else:
    print("Hər iki ədəd bərabərdir")

# 2. İstifadəçidən üç ədəd al və onların ortalamasını tap
x = float(input("Birinci ədədi daxil edin: "))
y = float(input("İkinci ədədi daxil edin: "))
z = float(input("Üçüncü ədədi daxil edin: "))

ortalama = (x + y + z) / 3
print("Ortalama:", ortalama)

# 3. İstifadəçidən bir ədəd al və onun mənfi, sıfır, yoxsa müsbət olduğunu təyin et
n = float(input("Bir ədəd daxil edin: "))

if n < 0:
    print("Mənfi")
elif n == 0:
    print("Sıfır")
else:
    print("Müsbət")

# 4. Ay nömrəsinə görə fəsli təyin et
month = int(input("Ay nömrəsini daxil edin (1-12): "))

if month in [12, 1, 2]:
    print("Qış")
elif month in [3, 4, 5]:
    print("Yaz")
elif month in [6, 7, 8]:
    print("Yay")
elif month in [9, 10, 11]:
    print("Payız")
else:
    print("Yanlış ay nömrəsi daxil etmisiniz")

# 5. Yaşa və sürücülük vəsiqəsinə görə mesaj göstər
age = int(input("Yaşınızı daxil edin: "))

if age >= 18:
    vesige = input("Sürücülük vəsiqən varmı? (bəli/xeyr): ").strip().lower()
    if vesige == "bəli":
        print("Maşın sürə bilərsən")
    else:
        print("Vəsiqə lazım")
else:
    print("Yaş çatmır")
