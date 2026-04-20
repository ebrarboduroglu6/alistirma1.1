name = input("Lütfen adınızı giriniz : ")

print("Merhaba", name , "Mevsim uygulamasına hoş geldiniz.")

mevsim = input("Lütfen mevsim bilgisini giriniz? Yaz/Kış/İlkbahar/Sonbahar : ")

mevsim = mevsim.lower().strip()

if mevsim == "yaz" :
    print("Hava sıcak, güneş gözlüğünü unutma.")
elif mevsim == "kış":
    print("Hava soğuk, kalın giyinmeyi ihmal etme.")
elif mevsim == "ilkbahar" :
    print("Hava mis gibi tadınız çıkar.")
elif mevsim == "sonbahar" :
    print("Dışarıda her an yağmur yağabilir, dikkat!")
else :
    print("Lütfen geçerli bir mevsim adı giriniz!")
