# Sequence Diagram - Sign Language AI

## Real-time Processing Flow

```
User Gesture → Camera → MediaPipe → WebSocket → FastAPI → Sequence Buffer
                                                            ↓
                                                    LSTM Prediction → Keywords
                                                            ↓
                                                Gemini API → Natural Text → WebSocket → UI Update

Time: < 1 second end-to-end
Data: 258 coordinates → Keywords → Vietnamese sentence
```

## Detailed Sequence

1. **User performs sign language gesture**
2. **Camera captures video stream** (30-60 FPS)
3. **MediaPipe processes frame**:
   - Detects hand landmarks
   - Extracts 21 3D coordinates per hand
   - Normalizes coordinates
4. **Frontend sends via WebSocket**:
   - JSON payload: `{type: "landmarks", data: [x,y,z,...], timestamp: 123456}`
   - Size: ~1KB per frame
5. **Backend receives and buffers**:
   - Adds to deque (60 frame window)
   - Checks if sequence is complete
6. **LSTM prediction**:
   - Preprocesses sequence
   - Runs inference
   - Returns predicted keywords
7. **Gemini API call**:
   - Sends prompt with keywords
   - Receives natural language response
8. **Response via WebSocket**:
   - `{type: "prediction", text: "Xin chào, cảm ơn bạn!"}`
9. **UI updates** with natural text

## Performance Metrics

- **Latency**: < 500ms for prediction
- **Throughput**: 30 FPS processing
- **Bandwidth**: < 30KB/s WebSocket traffic
- **Accuracy**: > 85% gesture recognition (target)