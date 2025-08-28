# Muhasebe Yönetim Sistemi

## 🎯 Proje Açıklaması

Kapsamlı muhasebe yönetim sistemi. Gelir-gider takibi, stok yönetimi, müşteri takibi, personel maaş yönetimi ve detaylı raporlama özellikleri.

## 🚀 Özellikler

### 📊 **Muhasebe Yönetimi**
- Gelir ve gider takibi
- Kategori bazında sınıflandırma
- Kar-zarar analizi
- Detaylı raporlama

### 📦 **Stok Yönetimi**
- Ürün takibi
- Kritik seviye uyarıları
- Kategori bazında sınıflandırma
- Fiyat yönetimi

### 👥 **Müşteri Yönetimi**
- Müşteri bilgileri
- Alacak takibi
- Fatura/fiş yönetimi
- Bireysel/Kurumsal ayrımı

### 👨‍💼 **Personel Yönetimi**
- Personel bilgileri
- Maaş yönetimi
- Avans takibi
- İzin yönetimi
- Maaş ödemeleri (15'lik ve kalan)

## 🏗️ Teknik Yapı

### **Backend**
- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Güçlü veritabanı
- **SQLAlchemy** - ORM ve veritabanı yönetimi
- **Pydantic** - Veri doğrulama

### **Frontend**
- **HTML5** - Modern web standartları
- **CSS3** - Responsive tasarım
- **JavaScript** - Dinamik etkileşim
- **Bootstrap** - UI framework

## 📁 Proje Yapısı

```
python_project/
├── backend/                 # Backend API
│   ├── main.py             # Ana FastAPI uygulaması
│   ├── models.py           # Veritabanı modelleri
│   ├── database.py         # Veritabanı bağlantısı
│   ├── requirements.txt    # Python paketleri
│   └── README.md          # Backend dokümantasyonu
├── HTML Dosyaları          # Frontend arayüzleri
│   ├── index.html          # Ana sayfa
│   ├── kar-zarar.html      # Kar-zarar takibi
│   ├── Personel-Maas.html  # Personel yönetimi
│   ├── stok-takip.html     # Stok yönetimi
│   └── ...                 # Diğer modüller
├── docs/                   # Dokümantasyon
├── tests/                  # Test dosyaları
└── README.md              # Bu dosya
```

## 🚀 Kurulum

### **Gereksinimler**
- macOS 10.15+
- Python 3.9+
- PostgreSQL 14+
- Homebrew

### **1. Projeyi İndir**
```bash
git clone <repository-url>
cd python_project
```

### **2. Backend Kurulumu**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### **3. PostgreSQL Kurulumu**
```bash
brew install postgresql@14
brew services start postgresql@14
psql postgres -c "CREATE DATABASE muhasebe_db;"
```

### **4. Backend'i Başlat**
```bash
cd backend
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### **5. Frontend'i Aç**
Tarayıcıda `index.html` dosyasını açın.

## 📱 Kullanım

### **Gelir-Gider Takibi**
1. `kar-zarar.html` dosyasını açın
2. Gelir ve gider ekleyin
3. Kategori bazında sınıflandırın
4. Kar-zarar analizini görün

### **Personel Yönetimi**
1. `Personel-Maas.html` dosyasını açın
2. Personel ekleyin
3. Maaş bilgilerini girin
4. Avans ve izin takibi yapın

### **Stok Yönetimi**
1. `stok-takip.html` dosyasını açın
2. Ürün ekleyin
3. Stok seviyelerini takip edin
4. Kritik seviye uyarılarını görün

## 🔧 API Endpoints

- `GET /health` - Sistem durumu
- `GET/POST /api/gelirler/` - Gelir yönetimi
- `GET/POST /api/giderler/` - Gider yönetimi
- `GET/POST /api/stok/` - Stok yönetimi
- `GET/POST /api/musteriler/` - Müşteri yönetimi
- `GET/POST /api/personel/` - Personel yönetimi
- `GET /api/analiz/ozet` - Kar-zarar analizi

## 📊 Veritabanı Şeması

### **Ana Tablolar**
- `gelirler` - Gelir kayıtları
- `giderler` - Gider kayıtları
- `stok` - Stok ürünleri
- `musteriler` - Müşteri bilgileri
- `personel` - Personel bilgileri

### **İlişkili Tablolar**
- `alacaklar` - Müşteri alacakları
- `fisler` - Fatura/fiş kayıtları
- `avanslar` - Personel avansları
- `izinler` - Personel izinleri
- `maas_odemeleri` - Maaş ödemeleri

## 🧪 Test

### **Backend Test**
```bash
cd backend
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/personel/
```

### **Frontend Test**
- HTML dosyalarını tarayıcıda açın
- Formları doldurun ve test edin
- API bağlantılarını kontrol edin

## 🚀 DMG Paketleme

Bu proje macOS için DMG dosyası olarak paketlenmeye hazırdır.

### **Paketleme Gereksinimleri**
- Xcode Command Line Tools
- create-dmg (Homebrew ile kurulabilir)

### **Paketleme Adımları**
1. Backend'i başlatın
2. Frontend dosyalarını test edin
3. DMG paketleme script'ini çalıştırın

## 📝 Lisans

Bu proje özel kullanım için geliştirilmiştir.

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun
3. Commit yapın
4. Push yapın
5. Pull Request oluşturun

## 📞 İletişim

- **Geliştirici:** Muhasebe Takip Sistemi
- **Versiyon:** 1.0.0
- **Son Güncelleme:** 2025

---

**Not:** Bu sistem production ortamında kullanılmadan önce güvenlik testlerinden geçirilmelidir.
