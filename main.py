from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os



#
#                        $$$$$$$                 $$$$             $$$$          $$$$$$$        $$$$$$$          $$$$$$$$$$$$$$$$$$$         $$$$$$$$$$$$$$$$$$$$$$
#                       $$$   $$$                $$$$             $$$$          $$$$$$$$      $$$$$$$$          $$$$$$$$$$$$$$$$$$$         $$$$$$$$$$$$$$$$$$$$$$
#                      $$$     $$$               $$$$             $$$$          $$$$$$$$$    $$$$$$$$$          $$$$$$$                        $$$$$$$$$$$$$$$$
#                     $$$       $$$              $$$$             $$$$          $$$$$$$$$$  $$$$$$$$$$          $$$$$$$                             $$$$$$
#                    $$$$$$$$$$$$$$$             $$$$$$$$$$$$$$$$$$$$$          $$$$$$  $$$$$$  $$$$$$          $$$$$$$$$$$$$$$$$$$                 $$$$$$
#                   $$$$$$$$$$$$$$$$$            $$$$$$$$$$$$$$$$$$$$$          $$$$$$   $$$$   $$$$$$          $$$$$$$$$$$$$$$$$$$                 $$$$$$
#                  $$$             $$$           $$$$             $$$$          $$$$$$    $$    $$$$$$          $$$$$$$                             $$$$$$
#                 $$$               $$$          $$$$             $$$$          $$$$$$          $$$$$$          $$$$$$$                             $$$$$$
#                $$$                 $$$         $$$$             $$$$          $$$$$$          $$$$$$          $$$$$$$$$$$$$$$$$$$                 $$$$$$
#               $$$                   $$$        $$$$             $$$$          $$$$$$          $$$$$$          $$$$$$$$$$$$$$$$$$$                 $$$$$$
#



# ------------------------------------------------------------------------------------------------------------
#                                                                                                            |
User_Name = ""                           ## KULLANICI ADINI YAZ                                              |
Password = ""                            ## ŞİFRENİ YAZ                                                      |
hedef_kullanıcı_adı = ""                 ## BAKMAK İSTEDİĞİN KİÇİNİN NİCKİNİ YAZ (KENDİNİ DE YAZABİLİRSİN)   |
#                                                                                                            |
# ------------------------------------------------------------------------------------------------------------


driver = webdriver.Chrome()  # Tarayıcı yolu doğru ayarlanmalı

# Instagram'a giriş yap
driver.get("https://www.instagram.com/accounts/login/")

# Giriş bilgilerini girin
time.sleep(2)  # Sayfanın yüklenmesi için bekleyin
username_input = driver.find_element(By.NAME, "username")
password_input = driver.find_element(By.NAME, "password")

username_input.send_keys(User_Name)  # Kullanıcı adı
password_input.send_keys(Password)  # Şifre
password_input.send_keys(Keys.RETURN)  # Giriş yapmak için enter tuşuna bas

print("Lütfen bir karaktere dokunun")
input()

# Giriş sonrası sayfanın yüklenmesini bekleyin
time.sleep(5)

def get_followers(target):
    # takipçi listesi
    followers_list = []
    # Hedef profil sayfasına git
    driver.get(f"https://www.instagram.com/{target}/")  # Takipçilerini çekmek istediğiniz profilin URL'sini girin

    # Takipçi butonuna tıklayın
    time.sleep(3)
    followers_button = driver.find_element(By.XPATH, "//a[contains(@href, '/followers/')]")
    followers_button.click()

    # Yüklenmesini Bekle
    time.sleep(2)

    # Takipçi listesini çekmek için sayfayı aşağı kaydır
    try:
        last_height = driver.execute_script("return arguments[0].scrollHeight",
                                            driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))
    except Exception as e:
        print("--- Takipçi Bulunamadı ---")
        print("\nHata Kodu : " + e)
        exit(-1)
    while True:

        # Sayfayı aşağı kaydır
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight",
                              driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))
        time.sleep(2)

        # Takipçilerin isimlerini çek
        # Takipçilerin bulunduğu div'leri seç
        followers_divs = driver.find_elements(By.CSS_SELECTOR,
                                              "div.xyi19xy.x1ccrb07.xtf3nb5.x1pc53ja.x1lliihq.x1iyjqo2.xs83m0k.xz65tgg.x1rife3k.x1n2onr6")

        # Her bir takipçi div'ini ele al
        for follower_div in followers_divs:
            # Takipçinin detaylarına ait olan div'leri seç
            detail_divs = follower_div.find_elements(By.CSS_SELECTOR,
                                                     "div.x1dm5mii.x16mil14.xiojian.x1yutycm.x1lliihq.x193iq5w.xh8yej3")
            for detail in detail_divs:
                # Detayları işleyin (nick isim ve çıkar butonu)
                text = detail.text
                parts = text.split("\n")  # Metni boşluklardan ayırarak parçalarına ayırıyoruz

                follower = f"> Kullanıcı Adı : {parts[0]} | Nick : {parts[1]}" if (
                        len(parts) > 2) else f"> Kullanıcı Adı : {parts[0]} |"
                if follower not in followers_list:
                    followers_list.append(follower)

        # Yeni yüklenen öğeler var mı kontrol et
        new_height = driver.execute_script("return arguments[0].scrollHeight",
                                           driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))

        # Eğer yüklenen öğe yoksa (scroll yüksekliği değişmediyse) çık
        if new_height == last_height:
            break

        last_height = new_height

    return followers_list

def get_following(target):
    # takip edilen listesi
    following_list = []
    # Hedef profil sayfasına git
    driver.get(f"https://www.instagram.com/{target}/")  # Takipçilerini çekmek istediğiniz profilin URL'sini girin

    # Takipçi butonuna tıklayın
    time.sleep(3)
    followers_button = driver.find_element(By.XPATH, "//a[contains(@href, '/following/')]")
    followers_button.click()

    # Yüklenmesini Bekle
    time.sleep(2)

    # Takipçi listesini çekmek için sayfayı aşağı kaydır
    try:
        last_height = driver.execute_script("return arguments[0].scrollHeight",
                                            driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))
    except Exception as e:
        print("--- Takip Edilen Bulunamadı ---")
        print("\nHata Kodu : " + e)
        exit(-1)
    while True:

        # Sayfayı aşağı kaydır
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight",
                              driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))
        time.sleep(2)

        # Takipçilerin isimlerini çek
        # Takipçilerin bulunduğu div'leri seç
        followers_divs = driver.find_elements(By.CSS_SELECTOR,
                                              "div.xyi19xy.x1ccrb07.xtf3nb5.x1pc53ja.x1lliihq.x1iyjqo2.xs83m0k.xz65tgg.x1rife3k.x1n2onr6")

        # Her bir takipçi div'ini ele al
        for follower_div in followers_divs:
            # Takipçinin detaylarına ait olan div'leri seç
            detail_divs = follower_div.find_elements(By.CSS_SELECTOR,
                                                     "div.x1dm5mii.x16mil14.xiojian.x1yutycm.x1lliihq.x193iq5w.xh8yej3")
            for detail in detail_divs:
                # Detayları işleyin (nick isim ve çıkar butonu)
                text = detail.text
                parts = text.split("\n")  # Metni boşluklardan ayırarak parçalarına ayırıyoruz
                following = f"> Kullanıcı Adı : {parts[0]} | Nick : {parts[1]}" if (
                        len(parts) > 2) else f"> Kullanıcı Adı : {parts[0]} |"
                if following not in following_list:
                    following_list.append(following)

        # Yeni yüklenen öğeler var mı kontrol et
        new_height = driver.execute_script("return arguments[0].scrollHeight",
                                           driver.find_element(By.XPATH, "//*[contains(@class, 'xyi19xy')]"))

        # Eğer yüklenen öğe yoksa (scroll yüksekliği değişmediyse) çık
        if new_height == last_height:
            break

        last_height = new_height

    return following_list


followers_list = get_followers(hedef_kullanıcı_adı)
following_list = get_following(hedef_kullanıcı_adı)

try:
    print(f"\n> Takipçi Sayısı : {len(followers_list)}")
    print(f"\n> Takip Edilen Sayısı : {len(following_list)}\n")
except:
    print("Hata oluştu")

# Takip ettiğiniz ama sizi takip etmeyenleri bulma
def takip_ettigim_beni_takip_etmeyenler(takipci_listesi, takip_edilenler_listesi):
    return [i for i in takip_edilenler_listesi if i not in takipci_listesi]

# Takip etmediğiniz ama sizi takip edenleri bulma
def takip_etmedigim_beni_takip_edenler(takipci_listesi, takip_edilenler_listesi):
    return [i for i in takipci_listesi if i not in takip_edilenler_listesi]

def liste_metin_olustur(liste,liste_adi):
    metin = "Nick : ({}) {} Listesi:\n\n".format(hedef_kullanıcı_adı, liste_adi)
    for eleman in liste:
        metin += "{}\n".format(eleman)
    return metin

def metin_dosyasina_kaydet(metin, dosya_adi):
    proje_dizini = os.getcwd()  # Şu anki çalışma dizini (projeyi çalıştırdığınız dizin)
    dosya_yolu = os.path.join(proje_dizini, dosya_adi)
    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        dosya.write(metin)

# Yeni listeyi oluşturma
beni_takip_etmeyenler = takip_ettigim_beni_takip_etmeyenler(followers_list,following_list)
takip_etmedigim_beni_takip_edenler = takip_etmedigim_beni_takip_edenler(followers_list, following_list)

# Metin içeriğini oluştur
metin_icerik = liste_metin_olustur(followers_list,"Takipçi")
metin_icerik2 = liste_metin_olustur(following_list,"Takip")
metin_icerik3 = liste_metin_olustur(beni_takip_etmeyenler, "Beni Takip Etmeyenler")
metin_icerik4 = liste_metin_olustur(takip_etmedigim_beni_takip_edenler, "Takip Etmediğim Beni Takip Edenler")

# Metin dosyasına projenin bulunduğu dizine kaydet
dosya_adi = "{} takipci_listesi.txt".format(hedef_kullanıcı_adı)
dosya_adi2 = "{} takip_listesi.txt".format(hedef_kullanıcı_adı)
dosya_adi3 = "{} beni_takip_etmeyenler.txt".format(hedef_kullanıcı_adı)
dosya_adi4 = "{} takip_etmedigim_beni_takip_edenler.txt".format(hedef_kullanıcı_adı)

metin_dosyasina_kaydet(metin_icerik, dosya_adi)
print("Metin dosyası başarıyla oluşturuldu ve proje dizinine kaydedildi:", dosya_adi)
metin_dosyasina_kaydet(metin_icerik2, dosya_adi2)
print("Metin dosyası başarıyla oluşturuldu ve proje dizinine kaydedildi:", dosya_adi2)
metin_dosyasina_kaydet(metin_icerik3, dosya_adi3)
print("Metin dosyası başarıyla oluşturuldu ve proje dizinine kaydedildi:", dosya_adi3)
metin_dosyasina_kaydet(metin_icerik4, dosya_adi4)
print("Metin dosyası başarıyla oluşturuldu ve proje dizinine kaydedildi:", dosya_adi4)




# Tarayıcıyı kapat
driver.quit()
