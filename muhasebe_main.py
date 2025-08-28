#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
import subprocess
import threading
import time
import os
import sys
from pathlib import Path

class MuhasebeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Muhasebe Yönetim Sistemi")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        
        # Backend process
        self.backend_process = None
        self.backend_running = False
        
        self.setup_ui()
        self.start_backend()
    
    def setup_ui(self):
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Başlık
        title_label = ttk.Label(main_frame, text="🏢 Muhasebe Yönetim Sistemi", 
                               font=("Arial", 20, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Durum bilgisi
        self.status_label = ttk.Label(main_frame, text="🔄 Backend başlatılıyor...", 
                                     font=("Arial", 12))
        self.status_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Butonlar
        ttk.Button(main_frame, text="🌐 Web Arayüzünü Aç", 
                  command=self.open_web_interface).grid(row=2, column=0, pady=10, padx=5)
        
        ttk.Button(main_frame, text="📊 Veritabanı Durumu", 
                  command=self.check_database).grid(row=2, column=1, pady=10, padx=5)
        
        ttk.Button(main_frame, text="🔄 Backend'i Yeniden Başlat", 
                  command=self.restart_backend).grid(row=3, column=0, pady=10, padx=5)
        
        ttk.Button(main_frame, text="📁 Proje Klasörünü Aç", 
                  command=self.open_project_folder).grid(row=3, column=1, pady=10, padx=5)
        
        # Log alanı
        log_frame = ttk.LabelFrame(main_frame, text="Sistem Logları", padding="10")
        log_frame.grid(row=4, column=0, columnspan=2, pady=(20, 0), sticky=(tk.W, tk.E))
        
        self.log_text = tk.Text(log_frame, height=8, width=70)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
    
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
                    self.status_label.config(text="✅ Backend çalışıyor - Port 8000")
                    self.log("✅ Backend başarıyla başlatıldı!")
                    
                    # Backend başladıktan sonra index.html'i otomatik aç
                    self.log("🌐 index.html otomatik olarak açılıyor...")
                    self.open_index_html()
                    
                else:
                    self.status_label.config(text="❌ Backend başlatılamadı")
                    self.log("❌ Backend başlatılamadı")
                    
            except Exception as e:
                self.log(f"❌ Hata: {str(e)}")
                self.status_label.config(text="❌ Backend hatası")
        
        threading.Thread(target=start_backend_thread, daemon=True).start()
    
    def open_index_html(self):
        """index.html dosyasını aç"""
        try:
            index_path = Path(__file__).parent / "index.html"
            if index_path.exists():
                # macOS'ta varsayılan tarayıcıda aç
                subprocess.run(["open", str(index_path)])
                self.log("✅ index.html başarıyla açıldı!")
            else:
                self.log("❌ index.html dosyası bulunamadı")
                # Alternatif olarak web arayüzünü aç
                self.open_web_interface()
        except Exception as e:
            self.log(f"❌ index.html açılamadı: {str(e)}")
            # Hata durumunda web arayüzünü aç
            self.open_web_interface()
    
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
        
        self.status_label.config(text="🔄 Backend yeniden başlatılıyor...")
        self.log("🔄 Backend yeniden başlatılıyor...")
        self.start_backend()
    
    def open_project_folder(self):
        """Proje klasörünü aç"""
        try:
            project_path = Path(__file__).parent
            subprocess.run(["open", str(project_path)])
            self.log("📁 Proje klasörü açıldı")
        except Exception as e:
)           self.log(f"❌ Proje klasörü açılamadı: {str(e)}")
    
    def on_closing(self):
        """Uygulama kapanırken"""
        if self.backend_process:
            self.backend_process.terminate()
            self.backend_process.wait()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = MuhasebeApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()