def sezar_sifreleme(metin, anahtar): # burda sezar şifreleme fonksiyonu oluşturuldu.
    sifreli_metin = ""
    for karakter in metin:
        if ord('a')<= ord(karakter) <= ord('z'):# burda küçük harflerde sadece kendi içinde şifrelenenmesi için yani doğru şifreleme yapılması için bu şekilde onluk sistemde sınırlar belirtildi.
            sifreli_metin += chr((((ord(karakter) + anahtar))%97)%26 +97)
        elif ord('A')<= ord(karakter) <= ord('Z'):# burdada büyük harflerde sadece kendi içinde şifrelenenmesi için onluk sistemde sınırlar belirtildi.
            sifreli_metin += chr((((ord(karakter) + anahtar))%65)%26 +65)
        else: # burda boşluk noktalama veya özel ifadeler girildiğinde olduğu gibi bıraklması için else kullanıldı.
            sifreli_metin += karakter
    return sifreli_metin
while True:
    print(" 1 Metnin ASCII Değerlerini Göster \n 2  Metni Şifrele \n 3 Şifreli Metni Çöz")
    islem = input(" yapmak istediğiniz işemi seçiniz")# işlem tercih menüsü 1 2 yada 3 girilmemesi durumda geçersiz diyip döngüden çıkılır.

    if islem == "1":
        metin = input("Merhaba bir metin giriniz:")
        for karakter in metin:
            print(karakter)
            print(ord(karakter))#ord fonksiyonu ile girilen metindeki karakterlerin onluk sistemdeki değerleri bulunur ve ekrana yazdırılır.
            print(bin(ord(karakter)))# bin fonksiyonuda onluk sistemdeki değerleri ikilik sisteme çevirir.
    elif islem == "2":
        metin_1 = input("şifrelenecek bir metin giriniz:") 
        anahtar = int(input("sayisal anahtar giriniz:"))   
        sifreli_metin = sezar_sifreleme(metin_1, anahtar)#burda oluşturduğumuz fonk çağrılır
        print("Şifreli Metin:", sifreli_metin)
    elif islem == "3":
        metin_2 = input("Şifreli metni giriniz:")
        anahtar_2 = int(input("sayisal anahtar giriniz:"))
        sifreli_metin = sezar_sifreleme(metin_2, anahtar_2)# burda izlediğim örnekler, kaynaklar ve yapay zeka anahtarın önüne - koyuyor ama ben koymadım onun yerine kendim denerken anahtarı eksi değerler alabilir diye düşündüm ve negatif değerler girdim bu şekilde de çalıştı. yani şifreyi çözerken eğer geri gitmek isterseniz önüne - koyun.
        print("Çözülmüş Metin:", sifreli_metin)
    else:
        print("Geçersiz İşlem")
        break# burda geçersiz işlem girildiğinde döngüden çıkılır ve program sonlanır.