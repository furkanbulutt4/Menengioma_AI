from flask import Flask, send_file, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
# Flutter (localhost:53107) ile Python (localhost:5000) sorunsuz konuşabilsin diye CORS izni veriyoruz
CORS(app) 

# Bir önceki adımda oluşturduğumuz resimlerin klasörü
KLASOR_YOLU = 'mr_dilimleri'

print("🚀 Python PACS Sunucusu Başlatılıyor...")

# Dışarıdan gelen dilim isteklerini karşılayan Endpoint (Kapı)
@app.route('/api/get_slice/<int:index>', methods=['GET'])
def get_slice(index):
    dosya_yolu = os.path.join(KLASOR_YOLU, f"dilim_{index}.jpg")
    
    # Eğer Flutter olmayan bir dilim (örneğin 200) isterse hata mesajı dön
    if not os.path.exists(dosya_yolu):
        return jsonify({"error": "Dilim bulunamadı", "max_slice": 154}), 404
        
    # Her şey yolundaysa resmi saniyeler içinde doğrudan tarayıcıya/Flutter'a fırlat
    return send_file(dosya_yolu, mimetype='image/jpeg')

if __name__ == '__main__':
    print("✅ Sistem Hazır! API şu adreste dinleniyor: http://localhost:5000")
    app.run(debug=True, port=5000)