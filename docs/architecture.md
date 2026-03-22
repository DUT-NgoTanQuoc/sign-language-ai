# Sign Language AI - Architecture Diagram

```
┌─────────────────┐    WebSocket    ┌─────────────────┐    REST API     ┌─────────────────┐
│   Frontend      │ ──────────────► │   Backend       │ ──────────────► │   Gemini AI     │
│   (React)       │   JSON 258pts   │   (FastAPI)     │   Keywords      │   (Google)      │
│                 │                 │                 │                 │                 │
│  ┌────────────┐ │                 │  ┌────────────┐ │                 │  ┌────────────┐ │
│  │ MediaPipe  │ │                 │  │   LSTM     │ │                 │  │  Natural    │ │
│  │ Hand Track │ │                 │  │  Model     │ │                 │  │ Language    │ │
│  └────────────┘ │                 │  └────────────┘ │                 │  └────────────┘ │
└─────────────────┘                 └─────────────────┘                 └─────────────────┘
         │                                 │                                 │
         ▼                                 ▼                                 ▼
    Camera Input                    Sequence Buffer                   Vietnamese Text
    (Real-time)                     (60 frames)                      (Natural speech)
```

## Data Flow

1. **Frontend**: MediaPipe captures hand landmarks (258 coordinates)
2. **WebSocket**: Sends lightweight JSON to backend (< 1KB/frame)
3. **Backend**: Buffers 60 frames for LSTM prediction
4. **LSTM**: Predicts keywords from gesture sequence
5. **Gemini**: Converts keywords to natural Vietnamese sentences
6. **Response**: Sends back natural language text via WebSocket