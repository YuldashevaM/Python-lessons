avtolar = ['audi', 'bmw', 'volvo', 'kia']
for avto in avtolar:
    if avto == "bmw":
        print(avto.upper())
    else: 
        print(avto.title())

ism = input('Ismingiz nima?\n>>>')
if ism.lower() == 'ali':
    print( "Salom, Ali")
else:
    print(f"Uzur, {ism.title()} biz Alini kutyapmiz.")


javob = float(input("12x6 nechiga teng?>>>"))
if javob !=72:
    print('javob hato')
else:
    print('to`g`ri')

yosh =int(input('Yoshingiz nechada?>>>'))
if yosh>=18:
    print("Hush kelibsiz!")
else:
    print('Kirish mumkin emas!')


login = input("Yangi login kiriting>>>")
if len(login)<=5:
    print(" Login 5 ta harfdan ko'proq bo'lishi kerak!")
else:
    print("Login saqlandi!")

yil = int(input("Tug'ilgan yilingizni kiriting>>>"))
if 2026-yil<18:
    print(f"Yoshingiz {2026-yil} da ekan.")
    print('Kirish mumkin emas!')
else:
    print("Xush kelibsiz!")

yosh = int(input("Yoshingiz nechida?>>>"))
if yosh >=65: print("Siz qaribsiz")
else: print("Siz yoshsiz")

x= int(input(" x ga qiymat bering>>>"))
y= int(input("y ga qiymat bering>>>"))
print("x>y")if x>y else print("x<y")


#Homework
cars = ['toyota', 'mazda', 'hyundai', 'gm', 'kia']
for car in cars:
    if car == "gm":
        print(car.upper())
    else:
        print(car.title())

        
cars = ['toyota', 'mazda', 'hyundai', 'gm', 'kia']
for car in cars:
    if car != "gm":
        print(car.title())
    else:
        print(car.upper())

ism = input("Loginningiz nima?>>>")
if ism.lower() == "admin":
    print("Xush kelibsiz, Admin. Foydalanuvchilar ro'yhatini ko'rasizmi?")
else:
    print(f"Xush kelibmiz, {ism.title()}!")
x = int(input("Birinchisi sonni kiriting>>>"))
y = int(input("Ikkinchi sonni kiriting>>>"))
if x==y: print("Sonlar teng")
else: print("Sonlar teng emas")

son = int(input('Istalgan sonni kiriting>>>'))
if son <0: print("Manfiy son")
else:
    print("Musbat son")        

son = float(input("Istalgan soningizni kiriting>>>"))
if son >0: 
    print(son**(1/2))
else:
    print("Msubat son kiriting>>>")