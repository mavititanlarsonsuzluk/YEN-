# 📋 Müşteri Alacakları Kullanım Kılavuzu

## 🎯 Genel Bakış

Kar-zarar.html sayfasındaki **Müşteri Alacakları** sekmesi, fiş takip sistemindeki müşteri verilerini ve alacak durumlarını otomatik olarak çekerek görselleştirir. Bu sistem, müşteri alacaklarını takip etmek ve finansal durumu analiz etmek için tasarlanmıştır.

## 🔗 Sistem Entegrasyonu

### Fiş Takip Sistemi Bağlantısı
- **Veri Kaynağı**: `localStorage` üzerinden fiş takip sistemi
- **Müşteri Listesi**: `fis-takip-customers` anahtarı
- **Alacak Verileri**: `fis-takip-alacak-{musteriId}` formatında

### Veri Yapısı
```javascript
// Müşteri verisi
{
    id: 1234567890,
    name: "ABC Şirketi",
    type: "kurumsal", // veya "toptan"
    date: "2025-01-15T10:30:00.000Z"
}

// Alacak verisi
"fis-takip-alacak-1234567890": "75000"
```

## 🚀 Kullanım Adımları

### 1. Müşteri Ekleme
1. **Fiş Takip Giriş** sayfasına gidin (`fis-takip-giris.html`)
2. **"Cari Müşteri Ekle"** butonuna tıklayın
3. Müşteri adını ve tipini girin (Toptan/Kurumsal)
4. Müşteriyi kaydedin

### 2. Fiş Takibi Yapma
1. **Fiş Takip** sayfasına gidin
2. Müşteri seçin
3. Ürün girişi yapın
4. Alacak tutarı otomatik hesaplanır

### 3. Alacak Verilerini Görüntüleme
1. **Kar-Zarar** sayfasına gidin (`kar-zarar.html`)
2. **"Müşteri Alacakları"** sekmesine tıklayın
3. **"Verileri Yenile"** butonuna tıklayın
4. Veriler otomatik olarak yüklenir

## 📊 Özellikler

### Özet Kartları
- **Toplam Müşteri**: Fiş takip sistemindeki müşteri sayısı
- **Toplam Alacak**: Tüm müşterilerin toplam alacak tutarı

### Müşteri Tablosu
- **Sıra**: Müşteri sıralaması (bakiyeye göre)
- **Müşteri Adı**: Müşteri ismi
- **Müşteri Tipi**: Toptan/Kurumsal (renkli badge)
- **Son Bakiye**: Güncel alacak tutarı
- **Durum**: Kritik/Orta/Düşük (renkli badge)
- **Son İşlem**: Son işlem tarihi
- **İşlemler**: Detay, Düzenle, Sil butonları

### Filtreleme
- **Tüm Müşteriler**: Tüm müşterileri göster
- **Kritik Alacak**: 100.000₺ üzeri
- **Orta Alacak**: 10.000₺ - 100.000₺ arası
- **Düşük Alacak**: 10.000₺ altı

### Grafik Görünümü
- En yüksek 10 müşterinin alacak dağılımı
- Bar chart formatında
- Dinamik güncelleme

## 🔧 Teknik Detaylar

### Ana Fonksiyonlar

#### `getMusteriVerileriFromFisTakip()`
- Fiş takip sisteminden müşteri verilerini çeker
- localStorage'dan müşteri listesini okur
- Her müşteri için alacak verilerini toplar
- Verileri işler ve formatlar

#### `loadMusteriVerileri()`
- Müşteri verilerini yükler
- Sistem durumunu kontrol eder
- Uygun görünümü gösterir

#### `refreshMusteriVerileri()`
- Verileri yeniden yükler
- Başarı mesajı gösterir
- Sistem durumunu günceller

### Durum Yönetimi
- **Kritik**: >100.000₺ (kırmızı arka plan)
- **Orta**: 10.000₺ - 100.000₺
- **Düşük**: <10.000₺

### Hata Yönetimi
- Fiş takip sisteminde müşteri yoksa özel mesaj
- Veri yüklenirken hata oluşursa kullanıcı bilgilendirilir
- Sistem durumu sürekli güncellenir

## 🧪 Test Etme

### Test Sayfası
`test-musteri-alacak.html` sayfası ile:
1. Test verisi oluşturabilirsiniz
2. Fonksiyonları test edebilirsiniz
3. localStorage verilerini kontrol edebilirsiniz

### Test Adımları
1. Test verisi oluşturun
2. Müşteri verilerini çek testini yapın
3. Kar-zarar sayfasına gidin
4. Müşteri alacakları sekmesini test edin

## 📱 Responsive Tasarım

- Mobil uyumlu tablo görünümü
- Esnek grid sistemi
- Touch-friendly butonlar
- Responsive grafik boyutları

## 🔒 Güvenlik

- Sadece localStorage verilerine erişim
- Veri değişikliği yapılmaz (salt okunur)
- Hata durumlarında güvenli fallback
- Kullanıcı verisi korunur

## 🚨 Sorun Giderme

### Veri Görünmüyor
1. Fiş takip sisteminde müşteri olduğundan emin olun
2. "Verileri Yenile" butonuna tıklayın
3. Console'da hata mesajlarını kontrol edin

### Sistem Durumu Hatalı
1. Sayfayı yenileyin
2. localStorage verilerini kontrol edin
3. Test sayfası ile veri bütünlüğünü test edin

### Grafik Görünmüyor
1. Chart.js kütüphanesinin yüklendiğinden emin olun
2. Canvas elementinin mevcut olduğunu kontrol edin
3. Veri formatını doğrulayın

## 📈 Gelecek Geliştirmeler

- [ ] Gerçek zamanlı veri güncelleme
- [ ] Excel/PDF export özellikleri
- [ ] Gelişmiş filtreleme seçenekleri
- [ ] Müşteri alacak geçmişi
- [ ] Otomatik hatırlatmalar
- [ ] API entegrasyonu

## 📞 Destek

Herhangi bir sorun yaşarsanız:
1. Console hata mesajlarını kontrol edin
2. Test sayfası ile veri bütünlüğünü test edin
3. localStorage verilerini manuel olarak kontrol edin

---

**Not**: Bu sistem fiş takip sistemi ile tam entegre çalışır. Müşteri alacak verilerini görmek için önce fiş takip sisteminde müşteri eklemeniz ve fiş takibi yapmanız gerekir.
