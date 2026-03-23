"""
Sign Language Learning Platform - Backend Server
Hệ thống học tập ngôn ngữ ký hiệu với AI nhận diện
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit, join_room, leave_room
import cv2
import numpy as np
import mediapipe as mp
import threading
import time
import os
from collections import deque
from tensorflow.keras.models import load_model
import base64
from io import BytesIO
import logging

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============= CẤU HÌNH =============
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../backend/app/models/hybrid_model_30tu.keras')
MEAN_PATH = os.path.join(os.path.dirname(__file__), '../backend/app/models/train_mean.npy')
STD_PATH = os.path.join(os.path.dirname(__file__), '../backend/app/models/train_std.npy')

# Load actions từ các thư mục training
def load_actions_from_folders():
    """Tự động lấy danh sách lớp từ thư mục dữ liệu."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidate_dirs = [
        os.path.join(base_dir, '../backend/app/data/npy_datas'),
        os.path.join(base_dir, '../backend/app/data/old_npydata'),
    ]

    data_dir = next((d for d in candidate_dirs if os.path.isdir(d)), None)
    if data_dir is None:
        # Fallback - các từ phổ biến
        return ['xin_chao', 'cam_on', 'tot', 'khong', 'dung', 'la', 'anh', 'chi', 'em', 'thay', 'co', 'ban']

    actions = sorted(
        name
        for name in os.listdir(data_dir)
        if os.path.isdir(os.path.join(data_dir, name)) and not name.startswith('.')
    )

    return actions if actions else ['xin_chao', 'cam_on', 'tot', 'khong', 'dung', 'la', 'anh', 'chi', 'em', 'thay', 'co', 'ban']

ACTIONS = load_actions_from_folders()
CONFIDENCE_THRESHOLD = 0.5

mp_holistic = mp.solutions.holistic
mp_drawing = mp.solutions.drawing_utils

# Global model cache
model = None
train_mean = None
train_std = None

def load_model_data():
    """Load model và normalization data"""
    global model, train_mean, train_std
    try:
        if os.path.exists(MODEL_PATH):
            model = load_model(MODEL_PATH)
            logger.info("✓ Model loaded successfully")
        else:
            logger.warning("⚠ Model not found, using mock predictions")
            
        if os.path.exists(MEAN_PATH):
            train_mean = np.load(MEAN_PATH)
        else:
            train_mean = np.zeros(1860)  # Default shape
            
        if os.path.exists(STD_PATH):
            train_std = np.load(STD_PATH)
        else:
            train_std = np.ones(1860)
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        model = None

# ============= XỬ LÝ KEYPOINTS =============
def extract_raw_keypoints(results):
    """Cào đúng 162 giá trị thô (Pose thân trên + 2 tay)"""
    if results.pose_landmarks:
        pose = np.array([[res.x, res.y, res.z] for res in results.pose_landmarks.landmark[11:23]]).flatten()
    else:
        pose = np.zeros(12*3)
        
    if results.left_hand_landmarks:
        lh = np.array([[res.x, res.y, res.z] for res in results.left_hand_landmarks.landmark]).flatten()
    else:
        lh = np.zeros(21*3)
        
    if results.right_hand_landmarks:
        rh = np.array([[res.x, res.y, res.z] for res in results.right_hand_landmarks.landmark]).flatten()
    else:
        rh = np.zeros(21*3)
        
    return np.concatenate([pose, lh, rh])

def calculate_motion_score(buffer):
    """Tính vận tốc dựa trên sự di chuyển của bàn tay"""
    if len(buffer) < 2: 
        return 0.0
    seq = np.array(buffer)
    hands_only = seq[:, 36:] 
    diffs = np.abs(np.diff(hands_only, axis=0))
    return np.mean(np.sum(diffs, axis=1))

# ============= ROUTES =============
@app.route('/')
def index():
    """Trang chủ"""
    return render_template('index.html', actions=ACTIONS)

@app.route('/api/actions', methods=['GET'])
def get_actions():
    """API để lấy danh sách các từ có thể học"""
    return jsonify({
        'success': True,
        'actions': ACTIONS,
        'total': len(ACTIONS)
    })

@app.route('/api/lesson/<action_name>', methods=['GET'])
def get_lesson(action_name):
    """API để lấy thông tin bài học cho một từ"""
    if action_name not in ACTIONS:
        return jsonify({'success': False, 'error': 'Action not found'}), 404
    
    return jsonify({
        'success': True,
        'action': action_name,
        'description': f"Learn to sign: {action_name.replace('_', ' ')}",
        'tips': [
            "Keep your hands visible in the camera",
            "Make clear movements",
            "Relax your shoulders",
            "Look at the camera"
        ]
    })

# ============= WEBSOCKET EVENTS =============
@socketio.on('connect')
def handle_connect():
    """Khi client kết nối"""
    logger.info(f'Client connected: {request.sid}')
    emit('response', {'data': 'Connected to Sign Language Learning Platform'})

@socketio.on('disconnect')
def handle_disconnect():
    """Khi client ngắt kết nối"""
    logger.info(f'Client disconnected: {request.sid}')

@socketio.on('start_lesson')
def handle_start_lesson(data):
    """Khi client bắt đầu bài học"""
    action = data.get('action')
    user_id = request.sid
    
    logger.info(f'User {user_id} started lesson: {action}')
    
    if action not in ACTIONS:
        emit('lesson_error', {'error': 'Invalid action'})
        return
    
    emit('lesson_started', {
        'success': True,
        'action': action,
        'message': f'Learning: {action}'
    })

@socketio.on('process_frame')
def handle_process_frame(data):
    """Xử lý frame từ client (base64 encoded image)"""
    user_id = request.sid
    target_action = data.get('target_action')
    
    try:
        # Decode image
        image_data = data.get('image')
        nparr = np.frombuffer(base64.b64decode(image_data.split(',')[1]), np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if frame is None:
            emit('frame_processed', {'success': False, 'error': 'Invalid image'})
            return
        
        # Process với MediaPipe
        with mp_holistic.Holistic(min_detection_confidence=0.5, min_tracking_confidence=0.5) as holistic:
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = holistic.process(image)
            image.flags.writeable = True
            
            # Extract keypoints
            keypoints = extract_raw_keypoints(results)
            
            # Prediction (nếu có model)
            prediction = None
            confidence = 0.0
            is_correct = False
            feedback = ""
            
            if model is not None:
                # Chuẩn hóa
                keypoints_norm = (keypoints - train_mean) / (train_std + 1e-7)
                X_input = np.expand_dims(keypoints_norm, axis=0)
                
                # Predict
                predictions = model.predict(X_input, verbose=0)[0]
                best_idx = np.argmax(predictions)
                best_conf = float(predictions[best_idx])
                prediction = ACTIONS[best_idx]
                confidence = best_conf
                
                # Kiểm tra đúng/sai
                if best_conf > CONFIDENCE_THRESHOLD:
                    is_correct = (prediction == target_action)
                    if is_correct:
                        feedback = f"✓ Correct! You signed '{prediction}' correctly!"
                    else:
                        feedback = f"✗ Wrong! You signed '{prediction}' but target was '{target_action}'"
                else:
                    feedback = "⚠ Low confidence, please try again"
            
            # Send response
            emit('frame_processed', {
                'success': True,
                'prediction': prediction,
                'confidence': confidence,
                'is_correct': is_correct,
                'feedback': feedback,
                'target': target_action
            })
            
    except Exception as e:
        logger.error(f'Error processing frame: {e}')
        emit('frame_processed', {'success': False, 'error': str(e)})

# ============= MAIN =============
if __name__ == '__main__':
    # Load model data trước khi chạy server
    load_model_data()
    
    logger.info(f"Available actions: {ACTIONS}")
    logger.info(f"Server starting on http://0.0.0.0:5000")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
