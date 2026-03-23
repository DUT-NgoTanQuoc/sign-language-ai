# 🎓 Sign Language Learning Platform

## Giới thiệu
Một nền tảng web giúp học sinh học tập ngôn ngữ ký hiệu với sự hỗ trợ của AI. Mỗi học sinh sử dụng camera trực tiếp trên máy tính, AI sẽ nhận diện chính xác các cử chỉ và cung cấp phản hồi tức thì.

## Kiến trúc hệ thống

```
┌─────────────────────────────────────────────────────┐
│         Client (Web Browser - Port 3000)            │
│  ┌─────────────────────────────────────────────┐   │
│  │  • Camera capture (Real-time)                │   │
│  │  • Display lessons & feedback                │   │
│  │  • Show statistics                           │   │
│  │  • WebSocket communication                   │   │
│  └─────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────┘
                 │ WebSocket
                 ▼
┌─────────────────────────────────────────────────────┐
│      Backend Server (Flask + SocketIO - Port 5000)  │
│  ┌─────────────────────────────────────────────┐   │
│  │  • Receive frame từ client                   │   │
│  │  • Process với MediaPipe                     │   │
│  │  • Predict với AI model (hybrid_model)       │   │
│  │  • Send feedback & statistics                │   │
│  │  • Manage multiple concurrent users          │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  AI Models:                                  │   │
│  │  • hybrid_model_30tu.keras (trained LSTM)   │   │
│  │  • MediaPipe Holistic (keypoint detection)   │   │
│  └─────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

## Installation

### 1. Yêu cầu hệ thống
- Python 3.8+
- Node.js 14+ (optional, nếu chạy client riêng)
- Camera/Webcam

### 2. Cài đặt Backend

```bash
cd learning-platform/server

# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Cài đặt dependencies
pip install -r requirements.txt
```

### 3. Chuẩn bị Model

Đảm bảo các file này tồn tại:
- `../backend/app/models/hybrid_model_30tu.keras` (9.8 MB - Trained LSTM model)
- `../backend/app/models/train_mean.npy` (Normalization mean)
- `../backend/app/models/train_std.npy` (Normalization std)

## Chạy ứng dụng

### Backend Server
```bash
cd learning-platform/server
python app.py
```

Server sẽ chạy trên: `http://localhost:5000`

Logs:
```
2026-03-23 10:15:32 INFO - Available actions: ['xin_chao', 'cam_on', 'tot', ...]
2026-03-23 10:15:32 INFO - ✓ Model loaded successfully
2026-03-23 10:15:32 INFO - Server starting on http://0.0.0.0:5000
```

### Truy cập Web Interface

Mở trình duyệt: `http://localhost:5000`

## Cách sử dụng

### Cho Học sinh:
1. **Chọn bài học**: Click vào từ muốn học ở danh sách bên trái
2. **Cho phép camera**: Trình duyệt sẽ yêu cầu quyền truy cập camera
3. **Bắt đầu luyện tập**: Click "▶ Start Practice"
4. **Thực hiện cử chỉ**: Làm cử chỉ ký hiệu theo yêu cầu
5. **Nhận phản hồi**:
   - ✓ Correct! (xanh) - Đúng rồi
   - ✗ Wrong! (đỏ) - Sai, thử lại
   - ⚠ Low confidence - Độ tin cậy thấp
6. **Xem thống kê**: Panel bên phải hiển thị:
   - Số lần thử
   - Số lần đúng
   - Độ chính xác (%)
   - Độ tin cậy của dự đoán cuối cùng

## Features

### Client-side
- ✅ Real-time camera capture
- ✅ Live feedback (✓/✗)
- ✅ Statistics tracking
- ✅ Responsive UI (desktop, tablet, mobile)
- ✅ WebSocket real-time communication
- ✅ Offline-ready (graceful degradation)

### Server-side
- ✅ Multi-user support (WebSocket)
- ✅ Real-time AI predictions
- ✅ Frame processing pipeline
- ✅ MediaPipe keypoint extraction
- ✅ Model inference (LSTM)
- ✅ Concurrent request handling
- ✅ REST API endpoints

## API Endpoints

### GET `/`
Trang chủ web interface

### GET `/api/actions`
Lấy danh sách tất cả các từ có thể học
```json
{
  "success": true,
  "actions": ["xin_chao", "cam_on", "tot", ...],
  "total": 12
}
```

### GET `/api/lesson/<action_name>`
Lấy thông tin chi tiết bài học
```json
{
  "success": true,
  "action": "xin_chao",
  "description": "Learn to sign: xin chao",
  "tips": ["Keep your hands visible...", ...]
}
```

## WebSocket Events

### Client → Server

**`connect`**
```
Khi client kết nối
```

**`start_lesson`**
```json
{
  "action": "xin_chao"
}
```

**`process_frame`**
```json
{
  "image": "data:image/jpeg;base64,...",
  "target_action": "xin_chao"
}
```

### Server → Client

**`response`**
```json
{
  "data": "Connected to Sign Language Learning Platform"
}
```

**`lesson_started`**
```json
{
  "success": true,
  "action": "xin_chao",
  "message": "Learning: xin_chao"
}
```

**`frame_processed`**
```json
{
  "success": true,
  "prediction": "xin_chao",
  "confidence": 0.95,
  "is_correct": true,
  "feedback": "✓ Correct! You signed 'xin chao' correctly!",
  "target": "xin_chao"
}
```

## Performance Notes

### Real-time Processing
- **Frame rate**: ~15-30 FPS (tuỳ máy)
- **Latency**: ~200-300ms (capture → predict → feedback)
- **Model inference**: ~50-100ms per frame

### Optimization Tips
1. **Server-side**: 
   - Model caching (đã làm)
   - Batch processing
   - GPU acceleration (nếu có)

2. **Client-side**:
   - Frame compression
   - Adaptive quality
   - Client-side caching

## Troubleshooting

### Camera không hoạt động
```
→ Kiểm tra quyền truy cập camera trong browser
→ Thử browser khác (Chrome, Firefox, Edge)
→ Kiểm tra kết nối USB
```

### Model không load
```
→ Kiểm tra đường dẫn file model
→ Kiểm tra bộ nhớ máy
→ Cài đặt lại TensorFlow: pip install --upgrade tensorflow
```

### WebSocket connection failed
```
→ Kiểm tra firewall
→ Kiểm tra server đang chạy
→ Kiểm tra port 5000 không bị chiếm
```

### Prediction không chính xác
```
→ Tăng độ sáng
→ Giữ tay ngoài camera
→ Làm cử chỉ rõ ràng hơn
→ Reposition camera
```

## Phát triển thêm

### Next Features
1. **User authentication** - Đăng nhập, lưu tiến độ
2. **Multiple cameras** - Hỗ trợ nhiều camera
3. **Recording** - Ghi lại những lần thực hành
4. **Leaderboard** - So sánh kết quả
5. **Mobile app** - Native app cho iOS/Android
6. **Gesture combinations** - Chuỗi cử chỉ phức tạp
7. **Real-time collaborations** - Học nhóm

### Customize Actions
Để thêm từ mới:
1. Train model với dữ liệu mới
2. Export model thành `.keras`
3. Update danh sách actions trong `app.py`

## License
MIT

## Liên hệ
- Email: ngo.tanquoc@dut.edu.vn
- GitHub: DUT-NgoTanQuoc

---

**Made with ❤️ for Sign Language Learners**
