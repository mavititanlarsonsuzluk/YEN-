#!/bin/bash

# Muhasebe Yönetim Sistemi Başlatıcı
echo "🚀 Muhasebe Yönetim Sistemi Başlatılıyor..."

# Terminal penceresini temizle
clear

# Renkli başlık
echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                🏢 MUHASEBE YÖNETİM SİSTEMİ                ║"
echo "║                        v1.0.0                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# PostgreSQL servisini başlat
echo "📊 PostgreSQL servisi başlatılıyor..."
brew services start postgresql

# Veritabanını oluştur (eğer yoksa)
echo "🗄️ Veritabanı kontrol ediliyor..."
psql postgres -c "CREATE DATABASE muhasebe_db;" 2>/dev/null || echo "ℹ️ Veritabanı zaten mevcut"

# Virtual environment'ı aktifleştir
echo "🐍 Python environment hazırlanıyor..."
source venv/bin/activate

# Gerekli paketleri yükle
echo "📦 Gerekli paketler yükleniyor..."
pip install -r backend/requirements.txt

# Backend'i başlat
echo "🔧 Backend başlatılıyor..."
cd backend
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000 &
BACKEND_PID=$!

# Backend'in başlamasını bekle
echo "⏳ Backend başlatılıyor, lütfen bekleyin..."
sleep 5

# Backend durumunu kontrol et
if kill -0 $BACKEND_PID 2>/dev/null; then
    echo "✅ Backend başarıyla başlatıldı!"
    echo "🌐 Backend URL: http://127.0.0.1:8000"
    echo ""
    
    # index.html'i aç
    echo "🌐 Frontend açılıyor..."
    cd ..
    open index.html
    
    echo ""
    echo "🎉 Sistem hazır! Tarayıcıda index.html açıldı."
    echo ""
    echo "📋 Kullanılabilir URL'ler:"
    echo "   • Ana Sayfa: http://127.0.0.1:8000"
    echo "   • API Docs: http://127.0.0.1:8000/docs"
    echo "   • Frontend: index.html (tarayıcıda açık)"
    echo ""
    echo "🔄 Backend'i durdurmak için: Ctrl+C"
    echo "📱 Uygulamayı kapatmak için bu terminal penceresini kapatın."
    echo ""
    
    # Backend'i bekle
    wait $BACKEND_PID
else
    echo "❌ Backend başlatılamadı!"
    echo "🔍 Hata detayları için logları kontrol edin."
    exit 1
fi
