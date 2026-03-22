# Sign Language AI - Nhận Diện Ngôn Ngữ Ký Hiệu

Hệ thống nhận diện ngôn ngữ ký hiệu thời gian thực sử dụng MediaPipe, LSTM và Gemini AI để chuyển đổi cử chỉ tay thành văn bản tự nhiên.

## 🏗️ Kiến Trúc Hệ Thống

### Luồng Dữ Liệu Tối Ưu Băng Thông

```
Frontend (Browser) → WebSocket → Backend (FastAPI) → LSTM Model → Gemini API → Frontend
     ↓                        ↓                        ↓                    ↓
MediaPipe JS             JSON siêu nhẹ            Dự đoán từ khóa     Tạo câu tự nhiên
258 tọa độ               < 1KB/frame              ["me", "want"]       "Xin chào, tôi muốn..."
```

### Cấu Trúc Thư Mục

```
sign-language-ai/
├── frontend/                     # React + MediaPipe
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Camera.js         # Camera với MediaPipe
│   │   │   ├── DisplayText.js    # Hiển thị kết quả
│   │   │   └── StatusBar.js      # Trạng thái kết nối
│   │   ├── services/
│   │   │   └── websocket.js      # Kết nối WS realtime
│   │   ├── utils/
│   │   │   └── mediapipe.js      # Xử lý landmark
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
│
├── backend/                      # FastAPI Server
│   ├── app/
│   │   ├── main.py               # Entry point
│   │   ├── routes/
│   │   │   └── websocket.py      # WS endpoint
│   │   ├── core/
│   │   │   ├── config.py         # Cấu hình
│   │   │   └── logger.py         # Logging
│   │   ├── models/
│   │   │   └── lstm_model.py     # Load model .h5
│   │   ├── services/
│   │   │   ├── predictor.py      # LSTM prediction
│   │   │   ├── gemini_service.py # Gemini API
│   │   │   └── sequence_buffer.py# Deque 60 frames
│   │   ├── schemas/
│   │   │   └── landmark.py       # Pydantic schemas
│   │   └── utils/
│   │       └── preprocess.py     # Tiền xử lý
│   ├── requirements.txt
│   └── .env                      # API keys
│
├── ai-model/                     # Training & Model
│   ├── data/                     # Dataset
│   ├── notebooks/
│   │   └── train.ipynb           # Jupyter training
│   ├── models/
│   │   └── lstm_sign_model.h5    # Trained model
│   └── train.py                  # Training script
│
├── docs/                         # Báo cáo đồ án
│   ├── architecture.png
│   ├── sequence_diagram.png
│   └── report.docx
│
├── docker-compose.yml            # Container orchestration
└── README.md
```

## 🚀 Cài Đặt & Chạy

### Yêu Cầu Hệ Thống

- Node.js 16+
- Python 3.8+
- Webcam
- 4GB RAM (khuyến nghị)

### 1. Clone & Setup

```bash
git clone <repository-url>
cd sign-language-ai
```

### 2. Backend Setup

```bash
cd backend

# Tạo virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Cài dependencies
pip install -r requirements.txt

# Cấu hình API key
cp .env.example .env
# Edit .env và thêm GEMINI_API_KEY
```

### 3. Frontend Setup

```bash
cd ../frontend

# Cài dependencies
npm install

# Chạy development server
npm start
```

### 4. AI Model Setup

```bash
cd ../ai-model

# Chuẩn bị dataset (CSV format)
# Chạy training
python train.py

# Hoặc dùng Jupyter notebook
jupyter notebook notebooks/train.ipynb
```

### 5. Chạy Hệ Thống

```bash
# Terminal 1: Backend
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Frontend
cd frontend
npm start
```

Truy cập: http://localhost:3000

## 🐳 Chạy Với Docker

```bash
# Build và chạy tất cả services
docker-compose up --build

# Hoặc chạy riêng lẻ
docker-compose up backend
docker-compose up frontend
```

## 🔧 Cấu Hình

### Backend (.env)

```env
GEMINI_API_KEY=your_gemini_api_key_here
HOST=0.0.0.0
PORT=8000
MODEL_PATH=../ai-model/models/lstm_sign_model.h5
SEQUENCE_LENGTH=60
LOG_LEVEL=INFO
```

### Model Classes

Cập nhật `predictor.py` với danh sách classes phù hợp:

```python
self.class_names = [
    'hello', 'thank_you', 'please', 'sorry', 'goodbye',
    'yes', 'no', 'help', 'friend', 'family', 'love',
    'eat', 'drink', 'bathroom', 'where', 'me', 'you',
    'want', 'need', 'happy', 'sad'
]
```

## 📊 Dataset Format

CSV format với landmark coordinates:

```csv
landmark_0_x,landmark_0_y,landmark_0_z,...,landmark_20_z,label
0.5,0.3,0.1,...,0.2,hello
...
```

## 🎯 Cách Sử Dung

1. **Cho phép truy cập camera** khi browser yêu cầu
2. **Ra dấu** trước camera (MediaPipe sẽ detect tự động)
3. **Xem kết quả** ở panel bên phải
4. **Kết quả** sẽ được Gemini AI chuyển thành câu tự nhiên

## 🔍 Troubleshooting

### Frontend Issues

```bash
# Clear cache
cd frontend
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Backend Issues

```bash
# Check Python version
python --version

# Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### Model Issues

- Đảm bảo model file `.h5` tồn tại
- Check sequence length trong config
- Verify landmark dimensions (258 values)

### WebSocket Issues

- Check firewall settings
- Verify backend đang chạy trên port 8000
- Check browser console cho connection errors

## 📈 Performance Optimization

### Frontend
- MediaPipe chạy local trong browser
- WebSocket binary mode cho low latency
- Debounced landmark processing

### Backend
- Async processing với FastAPI
- Sequence buffer để smooth predictions
- Gemini API caching cho repeated phrases

### Model
- LSTM với dropout để tránh overfitting
- Early stopping trong training
- Quantized model cho production

## 🤝 Contributing

1. Fork repository
2. Tạo feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

## 👥 Authors

- **Your Name** - *Initial work* - [YourGithub](https://github.com/yourgithub)

## 🙏 Acknowledgments

- [MediaPipe](https://mediapipe.dev/) - Hand tracking
- [TensorFlow](https://tensorflow.org/) - ML framework
- [Google Gemini](https://ai.google.dev/) - Natural language generation
- [FastAPI](https://fastapi.tiangolo.com/) - Backend framework