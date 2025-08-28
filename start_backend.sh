#!/bin/bash

echo "🚀 Muhaseben Backend Sunucusu Başlatılıyor..."
echo "================================================"

# Python virtual environment kontrolü
if [ ! -d "venv" ]; then
    echo "📦 Virtual environment oluşturuluyor..."
    python3 -m venv venv
fi

# Virtual environment'ı aktifleştir
echo "🔧 Virtual environment aktifleştiriliyor..."
source venv/bin/activate

# Gerekli paketleri yükle
echo "📚 Gerekli paketler yükleniyor..."
pip install -r backend/requirements.txt

# Veritabanını oluştur
echo "🗄️ Veritabanı oluşturuluyor..."
cd backend
python3 create_database.py

# Backend sunucusunu başlat
echo "🌐 Backend sunucusu başlatılıyor..."
echo "📍 URL: http://localhost:8000"
echo "📖 API Docs: http://localhost:8000/docs"
echo ""
echo "⏹️ Durdurmak için Ctrl+C tuşlayın"
echo "================================================"

uvicorn main:app --reload --host 0.0.0.0 --port 8000

