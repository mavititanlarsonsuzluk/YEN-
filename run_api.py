from muhasebe_main import app
from fastapi.middleware.cors import CORSMiddleware

# CORS'u burada ekliyoruz (orijinal dosyaya dokunmuyoruz)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # test için herkese izin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
