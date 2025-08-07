# Instagram Takipçi ve Takip Eden Kontrol Scripti

Bu Python projesi, Selenium kütüphanesini kullanarak Instagram girişi yapmanızı, belirli bir kullanıcının takipçi ve takip edilen listelerini çekmenizi ve bu listelerden analizler elde etmenizi sağlar.

## Özellikler

* Belirtilen bir Instagram kullanıcısının:

  * Takipçi listesini alır
  * Takip edilen listesini alır
  * Takip ettiğiniz ama sizi takip etmeyenleri listeler
  * Sizi takip eden ama sizin takip etmediğiniz kişileri listeler
* Tüm listeler proje klasörüne `.txt` dosyası olarak kaydedilir

## Gereksinimler

* Python 3.7+
* Google Chrome yüklü olmalı

### Python Bağlımlılıkları

```bash
pip install selenium
```

Ayrıca [ChromeDriver](https://sites.google.com/chromium.org/driver/) yükleyip sistem PATH'ine eklemelisiniz. Chrome sürümünüz ile uyumlu olmalıdır.

## Kurulum

1. `main.py` dosyasını indirip proje klasörüne koyun.
2. Kodun başındaki bilgileri doldurun:

```python
User_Name = "kendi_kullanici_adiniz"
Password = "sifreniz"
hedef_kullanıcı_adı = "takiplerini_incelemek_istedigin_kisi"
```

> ✨ Uyarı: Şifrenizle giriş yaptığınız için, hesabınızın güvenliğinden siz sorumlusunuz.

3. Terminalden çalıştırın:

```bash
python main.py
```

4. Girişten sonra terminalde "Bir karaktere dokunun" mesajı çıkar. Devam etmek için ENTER'a basın.

## Çıktılar

* `{kullanici_adı} takipci_listesi.txt`
* `{kullanici_adı} takip_listesi.txt`
* `{kullanici_adı} beni_takip_etmeyenler.txt`
* `{kullanici_adı} takip_etmedigim_beni_takip_edenler.txt`

## Notlar

* Instagram zaman zaman HTML yapısını değiştirebilir. Bu durumda kodda `XPATH` veya `CSS_SELECTOR` değişiklikleri yapmanız gerekir.
* Aşırı sayfa yenileme ve scroll hareketleri spam olarak algılanabilir. Kısıtlama riskine karşı dikkatli olun.

## Katkı

Kod geliştirilmeye açıktır. Pull request yollayabilir veya issue açabilirsiniz.

## Lisans

MIT Lisansı ile lisanslanmıştır.
