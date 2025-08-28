from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Test kullanıcıları
USERS = {
    "admin": {"password": "Admin123!", "role": "admin", "name": "Admin"},
    "testuser": {"password": "Test123!", "role": "user", "name": "Test User"}
}

@app.route('/')
def home():
    return {"message": "Muhaseben API çalışıyor!", "status": "success"}

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if username in USERS and USERS[username]['password'] == password:
        return jsonify({
            "access_token": f"token_{username}",
            "user": {
                "username": username,
                "role": USERS[username]['role'],
                "full_name": USERS[username]['name']
            },
            "message": "Giriş başarılı"
        })
    else:
        return jsonify({"detail": "Kullanıcı adı veya şifre yanlış"}), 401

@app.route('/api/auth/me')
def me():
    token = request.args.get('token', '')
    if token.startswith('token_'):
        username = token.split('_')[1]
        if username in USERS:
            return jsonify({
                "username": username,
                "role": USERS[username]['role'],
                "full_name": USERS[username]['name']
            })
    return jsonify({"detail": "Geçersiz token"}), 401

if __name__ == '__main__':
    print("🚀 Basit Backend başlatılıyor...")
    print("📱 Frontend: http://localhost:8001")
    print("🔧 Backend: http://localhost:8000")
    app.run(host='0.0.0.0', port=8000, debug=True)



























