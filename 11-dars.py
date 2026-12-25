#son = 50
#if son<0 :
    #print("Manfiy son")
#else:
    #print("Musbat son")

#yosh =int(input("Yoshingiz nechada?>>>"))
#if yosh<=4:
    #narh=0
   
#elif yosh<=12:
    #narh=5000
#elif yosh<=18:
    #narh=8000
#else:
    #narh=10000
#print(f"Sizga kirish {narh} so'm ")


#kun = input("Bugun nima kun?>>>")
#if kun.lower()=='shanba'or kun.lower() == 'yakshanba':
    #print("Bugunn dam olish kuni")
#else:
    #print("Bugun ish kuni!")

#kun= input('Bugun qaysi kun?>>>')
#harorat = float(input("Havo harorati qanday?>>>"))
#if kun.lower() =="yakshanba" or kun.lower() == "shanba" and harorat>=30:
    #print("Cho'milgani ketdik")
#elif kun.lower()=="yakshanba"or  kun.lower() == 'shanba' and harorat <30:
    #print("Uyda dam olamiz")
#else:
    #print("Ishga bor")

narh = 15000
choy =True
salat = False
non = True
kompot = True
assorti = True
#if choy:
    #print("Mijoz choy oldi")
    #narh = narh +3000
#if salat:
    #print("Mijoz salat oldi")
    #narh = narh +5000
#if non:
    #print("Mijoz non oldi")
    #narh = narh+2000
#if kompot:
    #print("Mijoz kompot oldi")
    #narh = narh +5000
#if assorti:
    #print("Mijoz assorti oldi")
    #narh = narh +15000
#print(f"Jami {narh} so'm")

#menu = ['osh', 'qazonkabob', 'shashlik', 'norin', 'somsa']
#buyurtmalar = ["osh", 'somsa', 'manti', 'shashlik']

#for taom in buyurtmalar:
    #if taom in menu:
        #print(f'Menuda {taom} bor')
    #else:
        #print(f"Menuda {taom} yo'q")


#Homework
#juft_son = int(input('Juft sonni kiriting>>>'))
#if juft_son%2:
    #print('Bu juft son emas')
#else: 
    #print("Rahmat!")

#yosh = int(input("Yoshingiz nechada?>>>"))
#if yosh<4 or yosh>60:
    #print("Chipta bepul")
#elif yosh<18:
    #print("Chipta narhi 10000 so'm")
#else: 
    #print("Chipta narhi 200000")

#x = float(input("Birinch sonni kiriting>>>"))
#y= float(input("Ikkinchi sonni kiriting>>>"))
#if x>y:
    #print(f"{x}>{y}")
#elif x==y: print(f"{x}={y}")
#else: print(f"{x}<{y}")

mahsulotlar = ['un', 'yog', 'shakar', 'olma', 'pomidor', 'novvot', 'kolbasa', 'sir', 'holva', 'gosht', 'tovuq']
savat = []
for n in range(5):
    savat.append(input(f"Savatga {n+1} ta mahsulot kiritng>>>"))

    bor_mahsulotlar=[]
    yoq_mahsulotlar=[]
for mahsulot in savat:
    if mahsulot in mahsulotlar:
        print(f"Do'konimizda {mahsulot} bor.")
        bor_mahsulotlar.append(mahsulot)]
    else:
        print(f"Do'konimizda {mahsulot} yo'q")
        yoq_mahsulotlar.append(mahsulot)