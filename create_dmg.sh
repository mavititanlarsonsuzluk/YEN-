#!/bin/bash

# Muhasebe Yönetim Sistemi DMG Paketleme Script'i
# macOS için DMG dosyası oluşturur

echo "🚀 Muhasebe Yönetim Sistemi DMG Paketleme Başlıyor..."
echo "=================================================="

# Gerekli araçları kontrol et
if ! command -v create-dmg &> /dev/null; then
    echo "❌ create-dmg bulunamadı. Kuruluyor..."
    brew install create-dmg
fi

# Proje adı ve versiyon
PROJECT_NAME="Muhasebe_Yonetim_Sistemi"
VERSION="1.0.0"
DMG_NAME="${PROJECT_NAME}_v${VERSION}.dmg"

# Geçici klasör oluştur
TEMP_DIR="temp_dmg"
APP_DIR="${TEMP_DIR}/${PROJECT_NAME}.app"

echo "📁 Geçici klasörler oluşturuluyor..."

# Eski klasörleri temizle
rm -rf "${TEMP_DIR}"
mkdir -p "${TEMP_DIR}"

# App bundle yapısı oluştur
mkdir -p "${APP_DIR}/Contents/MacOS"
mkdir -p "${APP_DIR}/Contents/Resources"
mkdir -p "${APP_DIR}/Contents/Resources/backend"
mkdir -p "${APP_DIR}/Contents/Resources/frontend"

echo "🔧 Backend dosyaları kopyalanıyor..."

# Backend dosyalarını kopyala
cp -r backend/* "${APP_DIR}/Contents/Resources/backend/"

echo "🌐 Frontend dosyaları kopyalanıyor..."

# Frontend HTML dosyalarını kopyala
cp *.html "${APP_DIR}/Contents/Resources/frontend/"
cp -r docs "${APP_DIR}/Contents/Resources/frontend/"

echo "📋 Info.plist oluşturuluyor..."

# Info.plist dosyası oluştur
cat > "${APP_DIR}/Contents/Info.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>muhasebe_app</string>
    <key>CFBundleIdentifier</key>
    <string>com.muhasebe.yonetim</string>
    <key>CFBundleName</key>
    <string>Muhasebe Yönetim Sistemi</string>
    <key>CFBundleVersion</key>
    <string>${VERSION}</string>
    <key>CFBundleShortVersionString</key>
    <string>${VERSION}</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleSignature</key>
    <string>????</string>
    <key>LSMinimumSystemVersion</key>
    <string>10.15</string>
    <key>NSHighResolutionCapable</key>
    <true/>
</dict>
</plist>
EOF

echo "🚀 Başlatma script'i oluşturuluyor..."

# Başlatma script'i oluştur
cat > "${APP_DIR}/Contents/MacOS/muhasebe_app" << 'EOF'
#!/bin/bash

# Muhasebe Yönetim Sistemi Başlatma Script'i
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RESOURCES_DIR="${SCRIPT_DIR}/../Resources"

echo "🚀 Muhasebe Yönetim Sistemi Başlatılıyor..."
echo "=============================================="

# PostgreSQL kontrol et
if ! brew services list | grep -q "postgresql.*started"; then
    echo "🐘 PostgreSQL başlatılıyor..."
    brew services start postgresql@14
    sleep 3
fi

# Veritabanı kontrol et
if ! psql postgres -c "SELECT 1" &> /dev/null; then
    echo "❌ PostgreSQL bağlantısı başarısız!"
    echo "PostgreSQL'in kurulu ve çalışır durumda olduğundan emin olun."
    read -p "Devam etmek için Enter'a basın..."
    exit 1
fi

# Veritabanı oluştur (yoksa)
if ! psql postgres -c "SELECT 1 FROM pg_database WHERE datname='muhasebe_db'" | grep -q "1 row"; then
    echo "🗄️ Veritabanı oluşturuluyor..."
    psql postgres -c "CREATE DATABASE muhasebe_db;"
fi

# Backend klasörüne git
cd "${RESOURCES_DIR}/backend"

# Virtual environment oluştur (yoksa)
if [ ! -d "venv" ]; then
    echo "🐍 Virtual environment oluşturuluyor..."
    python3 -m venv venv
fi

# Virtual environment'ı aktifleştir
source venv/bin/activate

# Paketleri yükle
echo "📦 Paketler yükleniyor..."
pip install -r requirements.txt

# Backend'i başlat
echo "🔧 Backend başlatılıyor..."
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000 &
BACKEND_PID=$!

# Backend'in başlamasını bekle
sleep 5

# Frontend'i aç
echo "🌐 Frontend açılıyor..."
open "${RESOURCES_DIR}/frontend/index.html"

echo "✅ Sistem başlatıldı!"
echo "Backend: http://127.0.0.1:8000"
echo "Frontend: index.html"
echo ""
echo "Sistemi durdurmak için Ctrl+C tuşlayın..."

# Script sonunda backend'i durdur
trap "echo '🛑 Backend durduruluyor...'; kill $BACKEND_PID; exit" INT
wait $BACKEND_PID
EOF

# Script'i çalıştırılabilir yap
chmod +x "${APP_DIR}/Contents/MacOS/muhasebe_app"

echo "📱 App bundle oluşturuldu!"

# DMG oluştur
echo "💾 DMG dosyası oluşturuluyor..."

create-dmg \
    --volname "Muhasebe Yönetim Sistemi" \
    --volicon "icon.icns" \
    --window-pos 200 120 \
    --window-size 600 400 \
    --icon-size 100 \
    --icon "${PROJECT_NAME}.app" 175 120 \
    --hide-extension "${PROJECT_NAME}.app" \
    --app-drop-link 425 120 \
    "${DMG_NAME}" \
    "${TEMP_DIR}"

echo "✅ DMG dosyası oluşturuldu: ${DMG_NAME}"

# Temizlik
echo "🧹 Geçici dosyalar temizleniyor..."
rm -rf "${TEMP_DIR}"

echo "🎉 DMG paketleme tamamlandı!"
echo "Dosya: ${DMG_NAME}"
echo "Boyut: $(du -h "${DMG_NAME}" | cut -f1)"
echo ""
echo "DMG dosyasını çift tıklayarak açabilirsiniz."






