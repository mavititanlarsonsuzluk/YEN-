#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import threading
import time
import webbrowser
import os
import sys
from pathlib import Path

class MuhasebeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🏢 Muhasebe Yönetim Sistemi")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Backend process
        self.backend_process = None
        self.backend_running = False
        
        # Renkler
        self.colors = {
            'primary': '#2E86AB',
            'secondary': '#A23B72',
            'success': '#F18F01',
            'warning': '#C73E1D',
            'light': '#F8F9FA',
            'dark': '#343A40'
        }
        
        self.setup_ui()
        self.start_backend()
    
    def setup_ui(self):
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Başlık
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="🏢 MUHASEBE YÖNETİM SİSTEMİ", 
                              font=("Arial", 24, "bold"), fg=self.colors['primary'])
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Kapsamlı İş Yönetim Çözümü", 
                                font=("Arial", 14), fg=self.colors['secondary'])
        subtitle_label.pack()
        
        # Durum bilgisi
        self.status_label = tk.Label(main_frame, text="🔄 Backend başlatılıyor...", 
                                    font=("Arial", 12), fg=self.colors['warning'])
        self.status_label.pack(pady=(0, 20))
        
        # Modüller frame
        modules_frame = ttk.LabelFrame(main_frame, text="📋 Sistem Modülleri", padding="20")
        modules_frame.pack(fill=tk.BOTH, expand=True)
        
        # Modüller grid (3x3)
        modules = [
            ("📋 Fiş Takip", "fis-takip.html", "#28A745"),
            ("💰 Cari Borç", "cari-borç.html", "#007BFF"),
            ("📦 Depo Takip", "depo-takip.html", "#FFC107"),
            ("👥 Personel Maaş", "Personel-Maas.html", "#DC3545"),
            ("📊 Kar Zarar", "kar-zarar.html", "#6F42C1"),
            ("💸 Nakit Akışı", "Nakit-Akışı.html", "#17A2B8"),
            ("📅 Ödeme Planı", "odeme-plani.html", "#FD7E14"),
            ("🏭 Tedarikçi", "cari-borç-tedarikçi.html", "#20C997"),
            ("💼 Müşteri Fiyat", "musterı fıyat teklıflerımız.html", "#E83E8C")
        ]
        
        for i, (name, file, color) in enumerate(modules):
            row = i // 3
            col = i % 3
            
            # Modül butonu
            btn = tk.Button(modules_frame, text=name, font=("Arial", 12, "bold"),
                           bg=color, fg="white", relief=tk.RAISED, bd=3,
                           command=lambda f=file: self.open_module(f))
            btn.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            # Hover efekti
            btn.bind("<Enter>", lambda e, b=btn: b.config(relief=tk.SUNKEN))
            btn.bind("<Leave>", lambda e, b=btn: b.config(relief=tk.RAISED))
        
        # Grid weights
        for i in range(3):
            modules_frame.columnconfigure(i, weight=1)
            modules_frame.rowconfigure(i, weight=1)
        
        # Alt bilgi
        info_frame = ttk.Frame(main_frame)
        info_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(info_frame, text="🔄 Backend'i Yeniden Başlat", 
                  command=self.restart_backend).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(info_frame, text="📊 Veritabanı Durumu", 
                  command=self.check_database).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(info_frame, text="🌐 Web Arayüzünü Aç", 
                  command=self.open_web_interface).pack(side=tk.LEFT, padx=5)
        
        # Log alanı
        log_frame = ttk.LabelFrame(main_frame, text="📝 Sistem Logları", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        self.log_text = tk.Text(log_frame, height=6, font=("Monaco", 10))
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
    
    def log(self, message):
        """Log mesajı ekle"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def start_backend(self):
        """Backend'i başlat"""
        def start_backend_thread():
            try:
                # PostgreSQL servisini başlat
                self.log("📊 PostgreSQL servisi başlatılıyor...")
                subprocess.run(["brew", "services", "start", "postgresql"], 
                             capture_output=True, text=True)
                
                # Veritabanını oluştur
                self.log("🗄️ Veritabanı kontrol ediliyor...")
                try:
                    subprocess.run(["psql", "postgres", "-c", "CREATE DATABASE muhasebe_db;"], 
                                 capture_output=True, text=True, timeout=10)
                    self.log("✅ Veritabanı oluşturuldu veya zaten mevcut")
                except:
                    self.log("ℹ️ Veritabanı zaten mevcut")
                
                # Virtual environment'ı aktifleştir
                self.log("🐍 Python environment hazırlanıyor...")
                venv_path = Path(__file__).parent / "venv"
                if venv_path.exists():
                    activate_script = venv_path / "bin" / "activate_this.py"
                    if activate_script.exists():
                        exec(activate_script.read_text(), {'__file__': str(activate_script)})
                
                # Gerekli paketleri yükle
                self.log("📦 Gerekli paketler yükleniyor...")
                requirements_path = Path(__file__).parent / "backend" / "requirements.txt"
                if requirements_path.exists():
                    subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements_path)], 
                                 capture_output=True, text=True)
                
                # Backend'i başlat
                self.log("🔧 Backend başlatılıyor...")
                backend_dir = Path(__file__).parent / "backend"
                self.backend_process = subprocess.Popen(
                    [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
                    cwd=backend_dir,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                
                # Backend'in başlamasını bekle
                time.sleep(3)
                
                if self.backend_process.poll() is None:
                    self.backend_running = True
                    self.status_label.config(text="✅ Backend çalışıyor - Port 8000", fg=self.colors['success'])
                    self.log("✅ Backend başarıyla başlatıldı!")
                else:
                    self.status_label.config(text="❌ Backend başlatılamadı", fg=self.colors['warning'])
                    self.log("❌ Backend başlatılamadı")
                    
            except Exception as e:
                self.log(f"❌ Hata: {str(e)}")
                self.status_label.config(text="❌ Backend hatası", fg=self.colors['warning'])
        
        threading.Thread(target=start_backend_thread, daemon=True).start()
    
    def open_module(self, filename):
        """Modül dosyasını aç"""
        try:
            file_path = Path(__file__).parent / filename
            if file_path.exists():
                # macOS'ta varsayılan uygulamada aç
                subprocess.run(["open", str(file_path)])
                self.log(f"✅ {filename} açıldı")
            else:
                self.log(f"❌ {filename} bulunamadı")
                messagebox.showerror("Hata", f"{filename} dosyası bulunamadı!")
        except Exception as e:
            self.log(f"❌ {filename} açılamadı: {str(e)}")
            messagebox.showerror("Hata", f"{filename} açılamadı: {str(e)}")
    
    def open_web_interface(self):
        """Web arayüzünü aç"""
        try:
            webbrowser.open("http://127.0.0.1:8000")
            self.log("🌐 Web arayüzü açıldı")
        except Exception as e:
            self.log(f"❌ Web arayüzü açılamadı: {str(e)}")
    
    def check_database(self):
        """Veritabanı durumunu kontrol et"""
        try:
            result = subprocess.run(["psql", "postgres", "-c", "SELECT version();"], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                self.log("✅ PostgreSQL bağlantısı başarılı")
                messagebox.showinfo("Veritabanı Durumu", "PostgreSQL bağlantısı başarılı!")
            else:
                self.log("❌ PostgreSQL bağlantısı başarısız")
                messagebox.showerror("Veritabanı Durumu", "PostgreSQL bağlantısı başarısız!")
        except Exception as e:
            self.log(f"❌ Veritabanı kontrol hatası: {str(e)}")
            messagebox.showerror("Hata", f"Veritabanı kontrol edilemedi: {str(e)}")
    
    def restart_backend(self):
        """Backend'i yeniden başlat"""
        if self.backend_process:
            self.backend_process.terminate()
            self.backend_process.wait()
            self.backend_running = False
        
        self.status_label.config(text="🔄 Backend yeniden başlatılıyor...", fg=self.colors['warning'])
        self.log("🔄 Backend yeniden başlatılıyor...")
        self.start_backend()
    
    def on_closing(self):
        """Uygulama kapanırken"""
        if self.backend_process:
            self.backend_process.terminate()
            self.backend_process.wait()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = MuhasebeGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()





