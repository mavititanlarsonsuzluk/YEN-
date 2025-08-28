#!/bin/bash

# Muhasebe Yönetim Sistemi - Kurulum Script'i
echo "🚀 Muhasebe Yönetim Sistemi Kurulumu Başlıyor..."
echo "================================================"

# Renkler
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Proje dizini
PROJECT_DIR="/Users/furkan_cadhotmail.com/python_project"
cd "$PROJECT_DIR"

echo -e "${BLUE}📁 Proje dizini: $(pwd)${NC}"

# 1. PostgreSQL Kurulumu
echo -e "\n${YELLOW}📊 PostgreSQL Kurulumu...${NC}"
if ! command -v psql &> /dev/null; then
    echo "PostgreSQL kurulu değil. Kuruluyor..."
    brew install postgresql@14
    brew services start postgresql@14
else
    echo -e "${GREEN}✅ PostgreSQL zaten kurulu${NC}"
    brew services start postgresql@14
fi

# 2. Veritabanı Oluşturma
echo -e "\n${YELLOW}🗄️ Veritabanı Oluşturuluyor...${NC}"
psql postgres -c "CREATE DATABASE muhasebe_db;" 2>/dev/null || echo -e "${GREEN}ℹ️ Veritabanı zaten mevcut${NC}"

# 3. Python Dependencies
echo -e "\n${YELLOW}🐍 Python Dependencies Kuruluyor...${NC}"
if [ -d "venv" ]; then
    echo "Virtual environment bulundu, aktifleştiriliyor..."
    source venv/bin/activate
else
    echo "Virtual environment oluşturuluyor..."
    python3 -m venv venv
    source venv/bin/activate
fi

# Gerekli paketleri yükle
echo "Gerekli paketler yükleniyor..."
pip install -r backend/requirements.txt

# 4. Uygulama Başlatma
echo -e "\n${YELLOW}🔧 Uygulama Başlatılıyor...${NC}"

# Backend'i başlat
cd backend
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000 &
BACKEND_PID=$!

# Backend'in başlamasını bekle
sleep 5

if kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${GREEN}✅ Backend başarıyla başlatıldı!${NC}"
    echo -e "${BLUE}🌐 Backend URL: http://127.0.0.1:8000${NC}"
    
    # Frontend'i aç
    cd ..
    echo -e "\n${YELLOW}🌐 Frontend Açılıyor...${NC}"
    open index.html
    
    echo -e "\n${GREEN}🎉 Kurulum Tamamlandı!${NC}"
    echo -e "${BLUE}================================${NC}"
    echo -e "${GREEN}✅ PostgreSQL: Çalışıyor${NC}"
    echo -e "${GREEN}✅ Backend: http://127.0.0.1:8000${NC}"
    echo -e "${GREEN}✅ Frontend: index.html açıldı${NC}"
    echo -e "\n${YELLOW}📋 Kullanılabilir Modüller:${NC}"
    echo -e "   • 📋 Fiş Takip"
    echo -e "   • 💰 Cari Borç"
    echo -e "   • 📦 Depo Takip"
    echo -e "   • 👥 Personel Maaş"
    echo -e "   • 📊 Kar Zarar"
    echo -e "   • 💸 Nakit Akışı"
    echo -e "   • 📅 Ödeme Planı"
    echo -e "   • 🏭 Tedarikçi"
    echo -e "   • 💼 Müşteri Fiyat"
    echo -e "\n${BLUE}🔄 Backend'i durdurmak için: Ctrl+C${NC}"
    echo -e "${BLUE}📱 Uygulamayı kapatmak için bu terminal penceresini kapatın${NC}"
    
    # Backend'i bekle
    wait $BACKEND_PID
else
    echo -e "${RED}❌ Backend başlatılamadı!${NC}"
    echo -e "${RED}🔍 Hata detayları için logları kontrol edin${NC}"
    exit 1
fi





