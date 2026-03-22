from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.sequence_buffer import SequenceBuffer
from app.services.predictor import SignLanguagePredictor
from app.services.gemini_service import GeminiService
from app.core.logger import logger

router = APIRouter()

# Global services
sequence_buffer = SequenceBuffer()
predictor = SignLanguagePredictor()
gemini_service = GeminiService()

@router.websocket("/ws/landmarks")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("WebSocket connection established")

    try:
        while True:
            # Receive landmarks data
            data = await websocket.receive_json()
            logger.debug(f"Received data: {data.get('type')}")

            if data.get('type') == 'landmarks':
                landmarks = data.get('data', [])

                # Add to sequence buffer
                sequence_buffer.add_frame(landmarks)

                # Check if we have enough frames for prediction
                if sequence_buffer.is_ready():
                    # Get sequence for prediction
                    sequence = sequence_buffer.get_sequence()

                    # Send processing status
                    await websocket.send_json({
                        "type": "processing",
                        "message": "Đang xử lý..."
                    })

                    try:
                        # Predict with LSTM model
                        prediction = predictor.predict(sequence)
                        logger.info(f"Prediction: {prediction}")

                        # Use Gemini to generate natural language
                        natural_text = await gemini_service.generate_text(prediction)
                        logger.info(f"Generated text: {natural_text}")

                        # Send result back to client
                        await websocket.send_json({
                            "type": "prediction",
                            "text": natural_text,
                            "raw_prediction": prediction
                        })

                        # Clear buffer after successful prediction
                        sequence_buffer.clear()

                    except Exception as e:
                        logger.error(f"Prediction error: {e}")
                        await websocket.send_json({
                            "type": "error",
                            "message": f"Lỗi xử lý: {str(e)}"
                        })

    except WebSocketDisconnect:
        logger.info("WebSocket connection closed")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        try:
            await websocket.send_json({
                "type": "error",
                "message": f"Lỗi kết nối: {str(e)}"
            })
        except:
            pass