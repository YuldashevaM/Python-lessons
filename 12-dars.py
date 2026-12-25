#25.12.2026
#12-dars Xatolar  ustida ishlash

#SintaxError
#print ("Hello world")


#IndentationError
#print("Hello world")
#print("o'ngacha sanaymiz")
#for n in range(10):
    #print(n+1)

#RunTimeError
#1.TypeError
#son= int(input("Istalgan son kiriting: "))
#print(f"{son} ning kvadrati {son**2} ga teng")


#2.NameError
#prit("Hello World")

#ValueError
#son =int(input("Istalgan sonnni kiriting:  "))
#if son>=0:
    #print("Musbat son")
#else: 
    #print('Manfiy son')


#Mantiqiy hatolar
#radius = 5
#pi =4.14
#aylana_yuzi = pi*radius**2
#print(aylana_yuzi)

#Homework
#son =float(input("Juft son kiriting:  "))
#if son%2!=0:
    #print("Bu son juft emas.")
#else:
    #print("Rahmat!")

# 38- qatorda qavs yopilmagan,  ikki xil qoshtirnoq qoyilgan
#rahmatdaa 2 ta qavs yopilgan

#yosh = int(input("Yoshingiz nechida?"))
#if yosh<=4 or yosh>60:
    #narh=0
#elif yosh < 18:
    #narh=10000
#else:
    #narh=20000
#print(f"Chipta {narh} so'm")


#x = float(input("Birinchi sonni kiriting:  "))
#y = float(input("Ikkinchi sonni kiriting:  "))
#if x ==y:
    #print(f"{x}={y}")
#elif x<y:
    #print(f"{x}<{y}")
#else:
    #print(f"{x}>{y}")


#mahsulotlar = ['un', "yog'", 'sovun', 'piyoz', 'kartoshka', 'olma', 'banan', 'uzum', 'qovun']
#savat = []
#for n in range(5):
    #savat.append(input(f"Savatga {n+1} - mahsulotni qo'shing  "))
#if savat:
    #for mahsulot in savat:
        #if mahsulot in mahsulotlar:
            #print(f"Do'konimizda {mahsulot} bor")
        #else:
            #print(f"Do'konimizda {mahsulot}  yo'q")
#else:
        #print("Savatingiz bo'sh")


users = ['alisher1983', 'aziza', 'yasina', 'umar']
login =input("Yangi login tanlang:  ")

if login.lower() in users:
    print("Login band, yangi login tanlang")
else:
    print("Hush kelibsiz")
